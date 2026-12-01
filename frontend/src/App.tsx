import { useCallback, useEffect, useState } from "react";
import type { FormEvent } from "react";
import { api, ApiError } from "./api";
import CargoCatalog from "./components/CargoCatalog";
import MotoristaHome from "./components/MotoristaHome";
import DeliveryStatusHistory from "./components/DeliveryStatusHistory";
import RouteAlternatives from "./components/RouteAlternatives";
import AutomaticRoutes from "./components/AutomaticRoutes";
import TemperatureForecast from "./components/TemperatureForecast";
import type { AuthUser, City, Delivery, DriverOption, ReferenceLocation, UserRole } from "./types";
import { DELIVERY_STATUS_LABELS } from "./types";

type Session = { access: string; refresh: string; user: AuthUser };
const SESSION_KEY = "feneme-session";
const ROLES: UserRole[] = ["GESTOR", "MOTORISTA"];
const SESSION_EXPIRED = "Sua sessão expirou. Entre novamente.";

function isKnownRole(role: unknown): role is UserRole {
  return ROLES.includes(role as UserRole);
}

// Checagem apenas de interface: a assinatura do token é validada pelo back-end.
function tokenMatchesUser(access: string, user: AuthUser): boolean {
  try {
    const payload = access.split(".")[1].replace(/-/g, "+").replace(/_/g, "/");
    const claims = JSON.parse(atob(payload)) as { role?: unknown; exp?: unknown };
    return claims.role === user.role && typeof claims.exp === "number" && claims.exp * 1000 > Date.now();
  } catch {
    return false;
  }
}

function readSession(): Session | null {
  try {
    const raw = sessionStorage.getItem(SESSION_KEY);
    if (!raw) return null;
    const session = JSON.parse(raw) as Session;
    if (isKnownRole(session.user?.role) && tokenMatchesUser(session.access, session.user)) return session;
    sessionStorage.removeItem(SESSION_KEY);
    return null;
  } catch {
    return null;
  }
}

function App() {
  const [session, setSession] = useState<Session | null>(readSession);
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [deliveries, setDeliveries] = useState<Delivery[]>([]);
  const [drivers, setDrivers] = useState<DriverOption[]>([]);
  const [locations, setLocations] = useState<ReferenceLocation[]>([]);
  const [cities, setCities] = useState<City[]>([]);
  const [origin, setOrigin] = useState("");
  const [destination, setDestination] = useState("");
  const [cargoDescription, setCargoDescription] = useState("");
  const [driverIds, setDriverIds] = useState<Record<number, string>>({});
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [deliveryError, setDeliveryError] = useState("");
  const [notice, setNotice] = useState("");

  const logout = useCallback((message = "") => {
    sessionStorage.removeItem(SESSION_KEY);
    setSession(null);
    setDeliveries([]);
    setDrivers([]);
    setDeliveryError("");
    setError(message);
    setNotice("");
  }, []);

  const expireSession = useCallback(() => logout(SESSION_EXPIRED), [logout]);

  // 401 com sessão ativa: token inválido ou expirado, volta ao login.
  const handleApiError = useCallback((e: unknown, fallback: string) => {
    if (e instanceof ApiError && e.status === 401) {
      logout(SESSION_EXPIRED);
      return;
    }
    setError(e instanceof ApiError ? e.message : fallback);
  }, [logout]);

  const loadDeliveries = useCallback(async (token: string) => {
    setLoading(true);
    setDeliveryError("");
    try {
      setDeliveries(await api.listDeliveries(token));
      setError("");
    } catch (e) {
      if (e instanceof ApiError && e.status === 401) {
        logout(SESSION_EXPIRED);
        return;
      }
      setDeliveryError(e instanceof ApiError ? e.message : "Erro ao consultar entregas.");
    } finally {
      setLoading(false);
    }
  }, [logout]);

  const loadDrivers = useCallback(async (token: string) => {
    try {
      setDrivers(await api.listDrivers(token));
    } catch (e) {
      handleApiError(e, "Erro ao consultar motoristas.");
    }
  }, [handleApiError]);

  const loadCities = useCallback(async (token: string) => {
    try {
      setCities(await api.listCities(token));
    } catch (e) {
      handleApiError(e, "Erro ao consultar a lista de cidades.");
    }
  }, [handleApiError]);

  const loadLocations = useCallback(async (token: string) => {
    try {
      setLocations(await api.listReferenceLocations(token));
    } catch (e) {
      handleApiError(e, "Erro ao consultar localidades de previsão.");
    }
  }, [handleApiError]);

  useEffect(() => {
    if (session?.user.role === "GESTOR") {
      void loadDeliveries(session.access);
      void loadDrivers(session.access);
      void loadLocations(session.access);
      void loadCities(session.access);
    }
  }, [session, loadDeliveries, loadDrivers, loadLocations, loadCities]);

  async function handleLogin(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true);
    setError("");
    setNotice("");
    try {
      const response = await api.login(username.trim(), password);
      if (!isKnownRole(response.user?.role)) {
        setError("Não foi possível realizar o login.");
        return;
      }
      sessionStorage.setItem(SESSION_KEY, JSON.stringify(response));
      setSession(response);
      setPassword("");
      setNotice("Login realizado com sucesso.");
    } catch (e) {
      // Mensagem genérica: não indica se o usuário existe (CT-14).
      setError(e instanceof ApiError && e.status !== 401 ? e.message : "Não foi possível realizar o login. Verifique usuário e senha.");
    } finally {
      setLoading(false);
    }
  }

  async function handleCreateDelivery(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!session) return;
    if (origin && origin === destination) {
      setError("O destino deve ser diferente da origem.");
      setNotice("");
      return;
    }
    setLoading(true);
    setError("");
    setNotice("");
    try {
      await api.createDelivery(session.access, {
        origin_city: Number(origin),
        destination_city: Number(destination),
        cargo_description: cargoDescription.trim(),
      });
      setOrigin("");
      setDestination("");
      setCargoDescription("");
      setNotice("Entrega cadastrada com sucesso.");
      await loadDeliveries(session.access);
    } catch (e) {
      handleApiError(e, "Não foi possível cadastrar a entrega.");
    } finally {
      setLoading(false);
    }
  }

  async function handleAssign(event: FormEvent<HTMLFormElement>, deliveryId: number) {
    event.preventDefault();
    if (!session) return;
    const driverId = Number(driverIds[deliveryId]);
    if (!Number.isInteger(driverId) || driverId <= 0) {
      setError("Selecione um motorista cadastrado.");
      return;
    }
    setLoading(true);
    setError("");
    setNotice("");
    try {
      await api.assignDriver(session.access, deliveryId, driverId);
      setNotice(`Motorista atribuído à entrega #${deliveryId}.`);
      await loadDeliveries(session.access);
    } catch (e) {
      handleApiError(e, "Não foi possível atribuir o motorista.");
    } finally {
      setLoading(false);
    }
  }

  if (!session) {
    return (
      <main className="login-shell" data-cy="login-page">
        <section className="login-card">
          <div className="brand-mark" aria-hidden="true">F</div>
          <p className="eyebrow">GESTÃO LOGÍSTICA</p>
          <h1>Bem-vindo ao Feneme</h1>
          <p className="muted">Entre com sua conta Feneme.</p>
          <form onSubmit={handleLogin} className="stack">
            <label>
              Usuário
              <input data-cy="login-username" autoComplete="username" value={username} onChange={(e) => setUsername(e.target.value)} required />
            </label>
            <label>
              Senha
              <input data-cy="login-password" type="password" autoComplete="current-password" value={password} onChange={(e) => setPassword(e.target.value)} required />
            </label>
            {error && <p className="message error" role="alert" data-cy="login-error">{error}</p>}
            {notice && <p className="message success" role="status">{notice}</p>}
            <button data-cy="login-submit" disabled={loading} type="submit">{loading ? "Entrando..." : "Entrar"}</button>
          </form>
          <p className="footnote">As contas são criadas pela administração do sistema. Não há cadastro público.</p>
        </section>
      </main>
    );
  }

  if (session.user.role === "MOTORISTA") {
    return <MotoristaHome key={session.user.id} user={session.user} token={session.access} onLogout={logout} />;
  }

  return (
    <main className="app-shell">
      <header className="topbar">
        <div className="brand">
          <div className="brand-mark small" aria-hidden="true">F</div>
          <div><strong>Feneme</strong><span>Gestão de entregas</span></div>
        </div>
        <div className="user-area">
          <span className="role-chip" data-cy="role-chip">Gestor</span>
          <span className="username">{session.user.username}</span>
          <button className="button-secondary" onClick={() => logout()} type="button">Sair</button>
        </div>
      </header>

      <section className="hero">
        <p className="eyebrow">PAINEL DE OPERAÇÕES</p>
        <h1>Acompanhamento das entregas</h1>
        <p>Consulte o status atual persistido de cada entrega, cadastre cargas e atribua um motorista responsável.</p>
      </section>

      {error && <p className="message error global-message" role="alert">{error}</p>}
      {notice && <p className="message success global-message" role="status">{notice}</p>}

      <div className="content-grid">
        <section className="panel">
          <div className="panel-heading">
            <div><p className="eyebrow">NOVA ENTREGA</p><h2>Cadastrar entrega</h2></div>
            <span className="step-number">01</span>
          </div>
          <form className="stack" onSubmit={handleCreateDelivery}>
            <label>
              Origem
              <select data-cy="delivery-origin" value={origin} onChange={(e) => setOrigin(e.target.value)} required>
                <option value="">Selecione a cidade de origem</option>
                {cities.map((city) => <option key={city.id} value={city.id}>{city.label}</option>)}
              </select>
            </label>
            <label>
              Destino
              <select
                data-cy="delivery-destination"
                value={destination}
                onChange={(e) => setDestination(e.target.value)}
                aria-invalid={origin !== "" && origin === destination}
                required
              >
                <option value="">Selecione a cidade de destino</option>
                {cities.map((city) => <option key={city.id} value={city.id}>{city.label}</option>)}
              </select>
              {origin !== "" && origin === destination && (
                <small className="field-error" role="alert">O destino deve ser diferente da origem.</small>
              )}
            </label>
            <label>
              Descrição da carga
              <textarea value={cargoDescription} onChange={(e) => setCargoDescription(e.target.value)} placeholder="Descreva o tipo de alimento ou carga transportada" maxLength={500} rows={3} required />
            </label>
            <button disabled={loading} type="submit">{loading ? "Salvando..." : "Cadastrar entrega"}</button>
          </form>
        </section>

        <section className="panel delivery-panel">
          <div className="panel-heading">
            <div><p className="eyebrow">ANDAMENTO</p><h2>Entregas e status atuais</h2></div>
            <span className="count-badge">{deliveries.length}</span>
          </div>
          <div className="list-toolbar">
            <span className="muted" role="status">{loading ? "Consultando dados persistidos..." : "Dados persistidos no sistema"}</span>
            <button className="button-secondary" type="button" disabled={loading} onClick={() => void loadDeliveries(session.access)}>Atualizar</button>
          </div>
          {deliveryError && (
            <p className="message error global-message" role="alert">
              Não foi possível consultar as entregas: {deliveryError}
              {deliveries.length > 0 && " A lista abaixo mostra os últimos dados carregados."}
            </p>
          )}
          {loading && deliveries.length === 0 ? (
            <p className="empty-state">Carregando entregas...</p>
          ) : deliveryError && deliveries.length === 0 ? (
            <p className="empty-state">Tente atualizar a consulta para carregar as entregas.</p>
          ) : deliveries.length === 0 ? (
            <div className="empty-state">
              <div className="empty-icon" aria-hidden="true">↗</div>
              <strong>Nenhuma entrega cadastrada</strong>
              <p>Quando uma entrega for criada, ela aparecerá aqui.</p>
            </div>
          ) : (
            <div className="delivery-list">
              {deliveries.map((delivery) => (
                <article className="delivery-card" key={delivery.id}>
                  <div className="delivery-card-top">
                    <span className="delivery-id">ENTREGA #{delivery.id}</span>
                    {delivery.needs_review && (
                      <span className="tag" title="Cadastrada antes da lista única de cidades; origem ou destino fora da lista.">revisar cidades</span>
                    )}
                    <span className="status-chip" data-status={delivery.status} aria-label={`Status atual: ${DELIVERY_STATUS_LABELS[delivery.status]}`}>{DELIVERY_STATUS_LABELS[delivery.status]}</span>
                  </div>
                  <div className="route">
                    <div><span className="route-dot origin-dot" /><div><small>ORIGEM</small><strong>{delivery.origin}</strong></div></div>
                    <div className="route-line" />
                    <div><span className="route-dot destination-dot" /><div><small>DESTINO</small><strong>{delivery.destination}</strong></div></div>
                  </div>
                  <div className="cargo"><small>CARGA</small><p>{delivery.cargo_description}</p></div>
                  <RouteAlternatives
                    delivery={delivery}
                    token={session.access}
                    disabled={loading}
                    onSaved={() => loadDeliveries(session.access)}
                    onSessionExpired={() => logout(SESSION_EXPIRED)}
                  />
                  <AutomaticRoutes
                    delivery={delivery}
                    token={session.access}
                    onSessionExpired={() => logout(SESSION_EXPIRED)}
                  />
                  <TemperatureForecast
                    deliveryId={delivery.id}
                    token={session.access}
                    locations={locations}
                    onSessionExpired={() => logout(SESSION_EXPIRED)}
                  />
                  <div className="assignment">
                    {delivery.assigned_driver_username ? (
                      <p className="assigned-label">Motorista responsável: <strong>{delivery.assigned_driver_username}</strong></p>
                    ) : (
                      <p className="muted">Ainda sem motorista atribuído.</p>
                    )}
                    <form onSubmit={(event) => void handleAssign(event, delivery.id)} className="assign-form">
                      <label htmlFor={`driver-${delivery.id}`}>Motorista cadastrado</label>
                      <div className="assign-controls">
                        <select
                          id={`driver-${delivery.id}`}
                          value={driverIds[delivery.id] ?? ""}
                          onChange={(e) => setDriverIds((current) => ({ ...current, [delivery.id]: e.target.value }))}
                          required
                        >
                          <option value="">Selecione um motorista...</option>
                          {drivers.map((driver) => (
                            <option value={driver.id} key={driver.id}>{driver.username} (ID {driver.id})</option>
                          ))}
                        </select>
                        <button type="submit" disabled={loading || drivers.length === 0}>Atribuir</button>
                      </div>
                      {drivers.length === 0 && <small className="muted">Cadastre um usuário com perfil Motorista no Admin para habilitar a atribuição.</small>}
                    </form>
                  </div>
                  <DeliveryStatusHistory
                    deliveryId={delivery.id}
                    token={session.access}
                    onSessionExpired={() => logout(SESSION_EXPIRED)}
                  />
                </article>
              ))}
            </div>
          )}
        </section>
      </div>
      <CargoCatalog token={session.access} onSessionExpired={expireSession} />
      <footer>Feneme · Sprint 1 · Gestão de entregas e cargas</footer>
    </main>
  );
}

export default App;
