/* US-18 (FT-120): carregamento da Maps JavaScript API no navegador.
   A chave é a do navegador (VITE_GOOGLE_MAPS_JS_KEY), restrita à Maps JavaScript API
   e aos sites autorizados no Google Cloud. Nunca é a chave do backend (FT-128). */

// A biblioteca do Google não tem tipos instalados no projeto; o uso fica restrito a este módulo e ao RouteMap.
// eslint-disable-next-line @typescript-eslint/no-explicit-any
export type GoogleMaps = any;

declare global {
  interface Window {
    google?: { maps?: GoogleMaps };
    __fenemeMapsReady?: () => void;
    gm_authFailure?: () => void;
  }
}

const LOAD_TIMEOUT_MS = 15000;

let loading: Promise<GoogleMaps> | null = null;
let authFailed = false;
const authListeners = new Set<() => void>();

export function mapsKey(): string {
  return (import.meta.env.VITE_GOOGLE_MAPS_JS_KEY ?? "").trim();
}

/** Avisa quando o Google recusa a chave (inválida, API desativada ou site não autorizado). */
export function onMapsAuthFailure(listener: () => void): () => void {
  if (authFailed) listener();
  authListeners.add(listener);
  return () => {
    authListeners.delete(listener);
  };
}

export function loadGoogleMaps(key: string): Promise<GoogleMaps> {
  if (window.google?.maps?.Map) return Promise.resolve(window.google.maps);
  if (loading) return loading;
  loading = new Promise<GoogleMaps>((resolve, reject) => {
    const timeout = window.setTimeout(() => reject(new Error("timeout")), LOAD_TIMEOUT_MS);
    window.gm_authFailure = () => {
      authFailed = true;
      authListeners.forEach((listener) => listener());
    };
    window.__fenemeMapsReady = async () => {
      try {
        const maps = window.google?.maps;
        if (!maps) throw new Error("indisponível");
        if (typeof maps.importLibrary === "function") {
          await Promise.all([maps.importLibrary("maps"), maps.importLibrary("marker")]);
        }
        window.clearTimeout(timeout);
        resolve(window.google!.maps);
      } catch (error) {
        window.clearTimeout(timeout);
        reject(error instanceof Error ? error : new Error("indisponível"));
      }
    };
    const script = document.createElement("script");
    script.src =
      "https://maps.googleapis.com/maps/api/js?v=weekly&loading=async&language=pt-BR&region=BR" +
      `&callback=__fenemeMapsReady&key=${encodeURIComponent(key)}`;
    script.async = true;
    script.onerror = () => {
      window.clearTimeout(timeout);
      reject(new Error("script"));
    };
    document.head.appendChild(script);
  });
  // Uma falha de rede não impede nova tentativa ao gerar as rotas outra vez.
  loading.catch(() => {
    loading = null;
    document.querySelectorAll('script[src^="https://maps.googleapis.com/maps/api/js"]').forEach((node) => node.remove());
  });
  return loading;
}
