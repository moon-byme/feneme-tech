import { useCallback, useEffect, useRef, useState } from "react";
import type { FormEvent } from "react";
import { api, ApiError } from "./api";
import CargoCatalog from "./components/CargoCatalog";
import MotoristaHome from "./components/MotoristaHome";
import DeliveryStatusHistory from "./components/DeliveryStatusHistory";
import AutomaticRoutes from "./components/AutomaticRoutes";
import TemperatureForecast from "./components/TemperatureForecast";
import type { AuthUser, CargoType, City, Delivery, DriverOption, ReferenceLocation, UserRole } from "./types";
import { DELIVERY_STATUS_LABELS } from "./types";
import { departureBounds, departureError, formatDeparture, inputToIso } from "./departure";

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
  const [cargoTypes, setCargoTypes] = useState<CargoType[]>([]);
  const [cargoType, setCargoType] = useState("");
  const [departure, setDeparture] = useState("");
  const [departureTouched, setDepartureTouched] = useState(false);
  const [driverIds, setDriverIds] = useState<Record<number, string>>({});
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [deliveryError, setDeliveryError] = useState("");
  const [notice, setNotice] = useState("");
  // FT-101: ao barrar o envio, o foco vai para o campo com erro.
  const destinationRef = useRef<HTMLSelectElement>(null);
  const departureRef = useRef<HTMLInputElement>(null);

  const clearSession = useCallback((message = "") => {
    sessionStorage.removeItem(SESSION_KEY);
    setSession(null);
    setDeliveries([]);
    setDrivers([]);
    setDeliveryError("");
    setError(message);
    setNotice("");
  }, []);

  const logout = useCallback(async (message = "") => {
    if (!message && session) {
      try {
        await api.logout(session.access, session.refresh);
      } catch (e) {
        // A sessão local deve ser encerrada mesmo se a API estiver indisponível.
        clearSession(e instanceof ApiError && !e.status
          ? "Sessão encerrada neste navegador, mas não foi possível confirmar a revogação no servidor."
          : "");
        return;
      }
    }
    clearSession(message);
  }, [session, clearSession]);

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

  const loadCargoTypes = useCallback(async (token: string) => {
    try {
      setCargoTypes(await api.listCargoTypes(token));
    } catch (e) {
      handleApiError(e, "Erro ao consultar o catálogo de tipos de carga.");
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
      void loadCargoTypes(session.access);
    }
  }, [session, loadDeliveries, loadDrivers, loadLocations, loadCities, loadCargoTypes]);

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
      destinationRef.current?.focus();
      return;
    }
    // RN-09: revalida na hora do envio, pois o horário atual avança com a página aberta.
    const departureMessage = departureError(departure);
    if (departureMessage) {
      setDepartureTouched(true);
      setError(departureMessage);
      setNotice("");
      departureRef.current?.focus();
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
        cargo_type: Number(cargoType),
        departure_at: inputToIso(departure),
      });
      setOrigin("");
      setDestination("");
      setCargoDescription("");
      setCargoType("");
      setDeparture("");
      setDepartureTouched(false);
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

  const bounds = departureBounds();
  const departureMessage = departureTouched || departure ? departureError(departure) : "";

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
              <input data-cy="login-username" autoComplete="username" value={username} onChange={(e) => setUsername(e.target.value)}
                aria-describedby={error ? "login-error" : undefined} required />
            </label>
            <label>
              Senha
              <input data-cy="login-password" type="password" autoComplete="current-password" value={password} onChange={(e) => setPassword(e.target.value)}
                aria-describedby={error ? "login-error" : undefined} required />
            </label>
            {error && <p className="message error" role="alert" id="login-error" data-cy="login-error">{error}</p>}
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
                ref={destinationRef}
                data-cy="delivery-destination"
                value={destination}
                onChange={(e) => setDestination(e.target.value)}
                aria-invalid={origin !== "" && origin === destination}
                aria-describedby={origin !== "" && origin === destination ? "destination-error" : undefined}
                required
              >
                <option value="">Selecione a cidade de destino</option>
                {cities.map((city) => <option key={city.id} value={city.id}>{city.label}</option>)}
              </select>
              {origin !== "" && origin === destination && (
                <small id="destination-error" className="field-error" role="alert" data-cy="delivery-destination-error">O destino deve ser diferente da origem.</small>
              )}
            </label>
            <label>
              Tipo de carga
              <select data-cy="delivery-cargo-type" value={cargoType} onChange={(e) => setCargoType(e.target.value)} required>
                <option value="">Selecione o tipo de carga</option>
                {cargoTypes.map((item) => (
                  <option key={item.id} value={item.id}>
                    {item.name} (limite {item.limit_c.toLocaleString("pt-BR", { minimumFractionDigits: 1 })} °C)
                  </option>
                ))}
              </select>
            </label>
            <label>
              Data e hora de saída
              <input
                ref={departureRef}
                data-cy="delivery-departure"
                type="datetime-local"
                value={departure}
                min={bounds.min}
                max={bounds.max}
                onChange={(e) => setDeparture(e.target.value)}
                onBlur={() => setDepartureTouched(true)}
                aria-invalid={departureMessage !== ""}
                aria-describedby={departureMessage ? "departure-hint departure-error" : "departure-hint"}
                required
              />
              <small id="departure-hint" className="muted">Horário de Brasília. Entre 1 hora e 5 dias a partir de agora.</small>
              {departureMessage && (
                <small id="departure-error" className="field-error" role="alert" data-cy="delivery-departure-error">{departureMessage}</small>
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
            {/* QA-R2-01: sem dados carregados, o contador não afirma que há zero entregas. */}
            <span className="count-badge" aria-label={deliveryError && deliveries.length === 0 ? "Total de entregas indisponível" : undefined}>
              {deliveryError && deliveries.length === 0 ? "—" : deliveries.length}
            </span>
          </div>
          <div className="list-toolbar">
            <span className="muted" role="status">{loading ? "Consultando dados persistidos..." : "Dados persistidos no sistema"}</span>
            <button className="button-secondary" type="button" disabled={loading} onClick={() => void loadDeliveries(session.access)}>Atualizar</button>
          </div>
          <div className="thermal-guide">
            <details data-cy="thermal-explanation">
              <summary>Como interpretar os indicadores térmicos</summary>
              <p><strong>Máxima (°C):</strong> maior temperatura prevista ao longo da rota.</p>
              <p><strong>Média (°C):</strong> temperatura média ponderada pelo tempo de percurso.</p>
              <p><strong>Minutos acima do limite:</strong> tempo estimado com temperatura acima do limite da carga.</p>
              <p><strong>Grau-hora (°C·h):</strong> exposição acumulada ao calor acima do limite. Por exemplo, 2 °C acima do limite por 3 horas equivalem a 6 °C·h.</p>
              <p><strong>Por que uma rota recebe destaque?</strong> A rota indicada é a de menor grau-hora. Se a diferença for menor que 0,5 °C·h, vence a mais rápida. Se todas ficarem dentro do limite, vence a de menor média.</p>
            </details>
            <p className="thermal-notice" data-cy="thermal-notice">Temperatura prevista do ambiente (Open-Meteo), não temperatura medida da carga.</p>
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
                  <div className="cargo" data-cy="delivery-cargo-departure">
                    <small>TIPO DE CARGA E SAÍDA</small>
                    {delivery.cargo_type_name && delivery.departure_at ? (
                      <p>
                        <strong>{delivery.cargo_type_name}</strong>
                        {delivery.cargo_type_limit_c !== null && ` (limite ${delivery.cargo_type_limit_c.toLocaleString("pt-BR", { minimumFractionDigits: 1 })} °C)`}
                        {" · saída em "}
                        <time dateTime={delivery.departure_at}>{formatDeparture(delivery.departure_at)}</time>
                      </p>
                    ) : (
                      <p className="muted">Não informados (entrega cadastrada antes da US-16).</p>
                    )}
                  </div>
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
                    {delivery.status === "ENTREGUE" ? (
                      <p className="muted" data-cy="assign-locked">Entrega concluída: o motorista responsável não pode ser alterado.</p>
                    ) : (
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
                    )}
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
