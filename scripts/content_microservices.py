TOPICS = {}

TOPICS["monolith-vs-microservices"] = {
    "summary": "Monolith means one deployable. Microservices means many small deployables. Both are valid choices. The right answer depends on team size, scaling needs, and operational maturity, not on what is fashionable.",
    "keywords": "monolith microservices architecture deployment",
    "body": """
<h2>The two extremes</h2>
<p>A monolith is one application. One codebase, one process, one deploy. Everything talks to everything via function calls. The classic Rails app, the classic Django app, most early-stage products.</p>
<p>Microservices is the opposite: many small services, each with its own codebase, database, and deploy. They talk over the network. Each service owns one business capability.</p>
<p>The world fell in love with microservices around 2014 because Netflix and Amazon evangelized them. Then half the teams that adopted them quietly went back to monoliths. The truth is in the middle.</p>

<h2>What monoliths give you</h2>
<ul>
<li><strong>Simple deploys.</strong> One artifact. One pipeline. One thing to monitor.</li>
<li><strong>Easy refactoring.</strong> The compiler or IDE can rename across the whole codebase.</li>
<li><strong>Strong consistency.</strong> One database, one transaction.</li>
<li><strong>Fast local development.</strong> Run it once, see everything.</li>
</ul>

<h2>What monoliths cost you (eventually)</h2>
<ul>
<li><strong>One slow team blocks all teams.</strong> Every change goes through the same deploy.</li>
<li><strong>Scaling is all-or-nothing.</strong> Need more capacity for one feature? You scale the whole thing.</li>
<li><strong>One bug can take down everything.</strong> A memory leak in some forgotten cron job kills the API.</li>
<li><strong>Tech stack lock-in.</strong> Whatever you started with, you live with for a long time.</li>
</ul>

<h2>What microservices give you</h2>
<ul>
<li><strong>Independent deploys.</strong> Teams ship on their own cadence.</li>
<li><strong>Targeted scaling.</strong> The video service can run on 100 boxes; the auth service on 5.</li>
<li><strong>Tech freedom.</strong> Each service picks its language and database.</li>
<li><strong>Failure isolation.</strong> One service down doesn't take everything else.</li>
</ul>

<h2>What microservices cost you</h2>
<ul>
<li><strong>Massive operational burden.</strong> 50 services means 50 deploys, 50 dashboards, 50 on-call rotations.</li>
<li><strong>Distributed systems problems everywhere.</strong> Network failures, eventual consistency, partial deploys.</li>
<li><strong>Cross-service refactoring is hard.</strong> Renaming a field touches multiple repos and APIs.</li>
<li><strong>Debugging requires tracing.</strong> A single user request goes through 8 services.</li>
</ul>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <text x="180" y="30" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="14" font-weight="700">MONOLITH</text>

  <rect x="60" y="60" width="240" height="180" rx="12" fill="#11141b" stroke="#7c5cff" stroke-width="2"/>
  <text x="180" y="90" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">one process</text>
  <rect x="80" y="105" width="90" height="30" rx="4" fill="#161a23" stroke="#7c5cff"/>
  <text x="125" y="125" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">orders</text>
  <rect x="190" y="105" width="90" height="30" rx="4" fill="#161a23" stroke="#7c5cff"/>
  <text x="235" y="125" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">payments</text>
  <rect x="80" y="145" width="90" height="30" rx="4" fill="#161a23" stroke="#7c5cff"/>
  <text x="125" y="165" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">users</text>
  <rect x="190" y="145" width="90" height="30" rx="4" fill="#161a23" stroke="#7c5cff"/>
  <text x="235" y="165" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">email</text>
  <rect x="80" y="195" width="200" height="30" rx="4" fill="#161a23" stroke="#7c5cff"/>
  <text x="180" y="215" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">shared database</text>

  <text x="520" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">MICROSERVICES</text>

  <rect x="380" y="60" width="80" height="60" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="420" y="80" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">orders</text>
  <ellipse cx="420" cy="105" rx="20" ry="6" fill="none" stroke="#22d3ee"/>

  <rect x="475" y="60" width="80" height="60" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="515" y="80" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">payments</text>
  <ellipse cx="515" cy="105" rx="20" ry="6" fill="none" stroke="#22d3ee"/>

  <rect x="570" y="60" width="80" height="60" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="610" y="80" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">users</text>
  <ellipse cx="610" cy="105" rx="20" ry="6" fill="none" stroke="#22d3ee"/>

  <rect x="380" y="135" width="80" height="60" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="420" y="155" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">email</text>
  <ellipse cx="420" cy="180" rx="20" ry="6" fill="none" stroke="#22d3ee"/>

  <rect x="475" y="135" width="80" height="60" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="515" y="155" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">search</text>
  <ellipse cx="515" cy="180" rx="20" ry="6" fill="none" stroke="#22d3ee"/>

  <rect x="570" y="135" width="80" height="60" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="610" y="155" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">analytics</text>
  <ellipse cx="610" cy="180" rx="20" ry="6" fill="none" stroke="#22d3ee"/>

  <text x="515" y="225" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">each owns its data, deploys independently</text>
</svg>
<div class="caption">Monolith puts everything in one box. Microservices split it. Both work; the cost profile differs.</div>
</div>

<h2>The senior decision framework</h2>
<p>Choose monolith if:</p>
<ul>
<li>The team is under 20 engineers.</li>
<li>The product is not yet scaled (sub-million users).</li>
<li>You don't yet have CI/CD, observability, container orchestration nailed.</li>
<li>The domain is not well understood. Microservices boundaries are very expensive to redraw.</li>
</ul>
<p>Choose microservices if:</p>
<ul>
<li>You have multiple teams that want independent deploy cycles.</li>
<li>Different parts of the system have wildly different scaling needs.</li>
<li>The domain is mature with clear, stable boundaries.</li>
<li>You have the operational maturity (Kubernetes, observability, on-call).</li>
</ul>

<div class="callout warn">
<strong>The "modular monolith" middle ground</strong>
A well-organized monolith with strict module boundaries gives you most of the benefits of microservices without the operational pain. Many successful companies (Shopify, Basecamp) run massive monoliths on purpose. Microservices later, if and when you need them.
</div>

<h2>Migration paths</h2>
<p>The path most companies actually take: start with a monolith. Once one part of it has different scaling, ownership, or release cadence needs, extract just that part as a service. Repeat as needed. Don't try to "go microservices" in one big rewrite. That's the move that ends careers.</p>
"""
}

TOPICS["api-gateway"] = {
    "summary": "An API gateway is the single entry point for clients into a system of microservices. It handles auth, rate limiting, routing, and request shaping so individual services can stay focused on business logic.",
    "keywords": "api gateway kong envoy aws apigateway routing auth",
    "body": """
<h2>The need for a gateway</h2>
<p>You have 30 microservices. The mobile app needs data from 8 of them to render the home screen. Without a gateway, the app makes 8 calls, handles 8 different auth flows, deals with 8 retry strategies. Painful. Slow.</p>
<p>The API gateway sits between clients and microservices. It does the cross-cutting work and forwards trimmed requests to the right backends. The client sees one well-shaped API; behind it, the swarm of services is hidden.</p>

<h2>What gateways typically do</h2>
<ul>
<li><strong>Routing.</strong> <code>/users/*</code> goes to the user service, <code>/orders/*</code> to the order service.</li>
<li><strong>Authentication and authorization.</strong> Validate tokens once at the edge. Backend services don't reinvent auth.</li>
<li><strong>Rate limiting.</strong> Per user, per IP, per API key.</li>
<li><strong>Request/response transformation.</strong> Mobile clients see a leaner JSON than the wire protocol.</li>
<li><strong>SSL termination.</strong> Terminate HTTPS once.</li>
<li><strong>Caching.</strong> Cache GET responses for popular reads.</li>
<li><strong>Circuit breaking and retries.</strong> Protect downstream services from being hammered.</li>
<li><strong>API composition.</strong> Sometimes the gateway calls multiple services and merges the responses.</li>
<li><strong>Logging and tracing.</strong> One place to capture request metadata.</li>
</ul>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <circle cx="80" cy="140" r="22" fill="none" stroke="#7c5cff" stroke-width="2"/>
  <text x="80" y="180" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">clients</text>

  <rect x="200" y="105" width="200" height="80" rx="10" fill="#11141b" stroke="#22d3ee" stroke-width="2"/>
  <text x="300" y="130" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">API GATEWAY</text>
  <text x="300" y="150" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">auth · rate limit · route</text>
  <text x="300" y="167" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">SSL · cache · log</text>

  <rect x="470" y="50" width="180" height="36" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="560" y="73" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">user service</text>

  <rect x="470" y="95" width="180" height="36" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="560" y="118" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">order service</text>

  <rect x="470" y="140" width="180" height="36" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="560" y="163" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">payment service</text>

  <rect x="470" y="185" width="180" height="36" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="560" y="208" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">notification service</text>

  <line x1="102" y1="140" x2="200" y2="140" stroke="#6b7280"/>
  <line x1="400" y1="125" x2="470" y2="70" stroke="#22d3ee" marker-end="url(#agA)"/>
  <line x1="400" y1="135" x2="470" y2="115" stroke="#22d3ee" marker-end="url(#agA)"/>
  <line x1="400" y1="155" x2="470" y2="160" stroke="#22d3ee" marker-end="url(#agA)"/>
  <line x1="400" y1="170" x2="470" y2="200" stroke="#22d3ee" marker-end="url(#agA)"/>

  <defs><marker id="agA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#22d3ee"/></marker></defs>
</svg>
<div class="caption">One gateway, many services. Cross-cutting concerns live at the edge.</div>
</div>

<h2>Gateway vs reverse proxy vs load balancer</h2>
<p>An API gateway is a specialized reverse proxy with API-aware features. NGINX in basic mode is a reverse proxy. NGINX with auth modules and rate limiting is closer to a gateway. Kong, Tyk, AWS API Gateway, and Envoy with custom filters are full-fledged gateways.</p>

<h2>The Backend-for-Frontend (BFF) pattern</h2>
<p>Some teams run multiple gateways: one for mobile, one for web, one for partners. Each shapes responses for its consumer. The mobile gateway returns thin payloads optimized for low bandwidth. The web gateway returns richer ones. Same backend services, different facade.</p>

<div class="callout warn">
<strong>Don't put business logic in the gateway</strong>
The gateway is for cross-cutting concerns. Business rules belong in services. Once you start gating logic in the gateway ("if user is premium, route here"), you've created a hidden service nobody owns. Keep the gateway thin.
</div>

<h2>Failure modes</h2>
<p>The gateway is on the critical path of every request. If it dies, everything dies. Run multiple instances, with health checks, load balancers in front, fast failover. Test what happens when a downstream service is slow; the gateway must not stall on it.</p>
"""
}

TOPICS["service-discovery"] = {
    "summary": "When services come and go (scaling up, scaling down, redeploying), how does service A find a healthy instance of service B? Service discovery is the mechanism that answers that question dynamically.",
    "keywords": "service discovery consul eureka dns kubernetes",
    "body": """
<h2>Why dynamic discovery</h2>
<p>In a static world, you hardcode service B's address in service A's config. Easy. In a dynamic world (containers, autoscaling, rolling deploys), service B's instances change addresses constantly. Hardcoding doesn't work.</p>
<p>Service discovery solves this. Each service registers itself with a registry on startup. Other services query the registry to find healthy instances. As things come and go, the registry stays current.</p>

<h2>Two patterns</h2>
<p><strong>Client-side discovery.</strong> The client queries the registry, gets a list of instances, picks one (with its own load balancing), and sends the request directly. Examples: Eureka with Ribbon. Pro: no extra hop. Con: every client needs the registry library.</p>
<p><strong>Server-side discovery.</strong> The client sends to a fixed endpoint (a load balancer or proxy). The proxy queries the registry and forwards. Examples: Kubernetes Services, AWS ELB with target groups. Pro: clients are simpler. Con: extra hop.</p>

<h2>How instances register</h2>
<ul>
<li><strong>Self-registration.</strong> The service calls the registry on boot ("I'm here, port 8080") and sends heartbeats. Stops heartbeating when shutting down.</li>
<li><strong>Third-party registration.</strong> A platform component watches for new instances and registers them. Kubernetes works this way; pods are auto-registered with the Service.</li>
</ul>

<h2>How instances are removed</h2>
<p>Two flavors of failure detection:</p>
<ul>
<li><strong>Heartbeats.</strong> Service pings registry every N seconds. Miss too many → marked unhealthy.</li>
<li><strong>Active health checks.</strong> Registry actively probes each instance.</li>
</ul>
<p>Most production systems use both. Heartbeats for liveness, health checks for readiness.</p>

<div class="diagram">
<svg viewBox="0 0 700 240" xmlns="http://www.w3.org/2000/svg">
  <rect x="40" y="100" width="120" height="50" rx="8" fill="#11141b" stroke="#7c5cff"/>
  <text x="100" y="130" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">Service A</text>

  <rect x="280" y="40" width="160" height="50" rx="8" fill="#11141b" stroke="#22d3ee" stroke-width="2"/>
  <text x="360" y="60" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="13" font-weight="700">REGISTRY</text>
  <text x="360" y="78" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Consul / etcd</text>

  <rect x="540" y="60" width="120" height="36" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="600" y="83" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">B-1 ✓</text>

  <rect x="540" y="105" width="120" height="36" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="600" y="128" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">B-2 ✓</text>

  <rect x="540" y="150" width="120" height="36" rx="6" fill="#11141b" stroke="#f87171"/>
  <text x="600" y="173" text-anchor="middle" fill="#f87171" font-family="Inter,sans-serif" font-size="12">B-3 ✗</text>

  <line x1="540" y1="80" x2="440" y2="65" stroke="#22d3ee" stroke-dasharray="3 3"/>
  <line x1="540" y1="125" x2="440" y2="75" stroke="#22d3ee" stroke-dasharray="3 3"/>
  <line x1="540" y1="170" x2="440" y2="85" stroke="#f87171" stroke-dasharray="3 3"/>
  <text x="490" y="55" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="10">register/heartbeat</text>

  <line x1="160" y1="120" x2="280" y2="65" stroke="#7c5cff" marker-end="url(#sdA)"/>
  <text x="180" y="100" fill="#7c5cff" font-family="Inter,sans-serif" font-size="11">where is B?</text>

  <line x1="280" y1="80" x2="160" y2="135" stroke="#7c5cff" marker-end="url(#sdA)"/>
  <text x="180" y="170" fill="#7c5cff" font-family="Inter,sans-serif" font-size="11">use B-1 or B-2</text>

  <defs><marker id="sdA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#7c5cff"/></marker></defs>
</svg>
<div class="caption">Instances register with a central registry. Clients query the registry to find healthy instances.</div>
</div>

<h2>The tools</h2>
<ul>
<li><strong>Consul.</strong> Full-featured registry with health checks, KV store, and DNS interface.</li>
<li><strong>etcd.</strong> Fast KV store, used under Kubernetes.</li>
<li><strong>Eureka.</strong> Netflix's registry, popular in Java/Spring shops.</li>
<li><strong>Kubernetes Services.</strong> Built-in service discovery for k8s. DNS-based; <code>my-service.namespace.svc.cluster.local</code>.</li>
<li><strong>AWS Cloud Map / ELB.</strong> Hosted options.</li>
</ul>

<div class="callout tip">
<strong>If you're on Kubernetes</strong>
You already have service discovery. Use the built-in DNS. Don't add Consul or Eureka unless you have a specific reason. Layering registries causes more bugs than it solves.
</div>

<h2>Service mesh</h2>
<p>A service mesh (Istio, Linkerd) is a deeper layer that handles discovery, routing, security, and observability across all service-to-service traffic. A sidecar proxy runs alongside each service. Powerful for complex environments. Heavy for small ones. Adopt when complexity warrants it.</p>
"""
}

TOPICS["circuit-breaker"] = {
    "summary": "When a downstream service is failing, hammering it harder makes things worse. A circuit breaker stops calls from going through, gives the failing service time to recover, and protects your own system from cascading failure.",
    "keywords": "circuit breaker resilience hystrix failure cascading",
    "body": """
<h2>The cascading failure problem</h2>
<p>Service A calls service B. B is slow. A's threads start piling up waiting on B. A runs out of threads. A starts failing too. C calls A; same thing happens to C. Within minutes, half the system is down because of one slow service.</p>
<p>The circuit breaker cuts the chain. When A notices B is failing, A stops calling B for a while. A's threads stay free. A degrades gracefully (returns a default, errors quickly, falls back). B gets breathing room.</p>

<h2>The three states</h2>
<ol>
<li><strong>Closed.</strong> Normal operation. Calls pass through. The breaker counts failures.</li>
<li><strong>Open.</strong> Failure threshold exceeded. Calls fail immediately without trying. Breaker waits.</li>
<li><strong>Half-open.</strong> After a timeout, the breaker lets a few calls through to test the waters. If they succeed, go back to closed. If they fail, back to open.</li>
</ol>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <text x="350" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">CIRCUIT BREAKER STATES</text>

  <circle cx="150" cy="150" r="60" fill="#11141b" stroke="#34d399" stroke-width="2"/>
  <text x="150" y="145" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="14" font-weight="700">CLOSED</text>
  <text x="150" y="165" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">calls pass</text>

  <circle cx="350" cy="150" r="60" fill="#11141b" stroke="#f87171" stroke-width="2"/>
  <text x="350" y="145" text-anchor="middle" fill="#f87171" font-family="Inter,sans-serif" font-size="14" font-weight="700">OPEN</text>
  <text x="350" y="165" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">calls fail fast</text>

  <circle cx="550" cy="150" r="60" fill="#11141b" stroke="#fbbf24" stroke-width="2"/>
  <text x="550" y="145" text-anchor="middle" fill="#fbbf24" font-family="Inter,sans-serif" font-size="14" font-weight="700">HALF-OPEN</text>
  <text x="550" y="165" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">test calls</text>

  <line x1="210" y1="135" x2="290" y2="135" stroke="#f87171" marker-end="url(#cbA)"/>
  <text x="250" y="125" text-anchor="middle" fill="#f87171" font-family="Inter,sans-serif" font-size="11">N failures</text>

  <line x1="410" y1="135" x2="490" y2="135" stroke="#fbbf24" marker-end="url(#cbB)"/>
  <text x="450" y="125" text-anchor="middle" fill="#fbbf24" font-family="Inter,sans-serif" font-size="11">timeout</text>

  <path d="M 540 215 Q 350 250 165 215" stroke="#34d399" fill="none" marker-end="url(#cbC)"/>
  <text x="350" y="255" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="11">test calls succeed</text>

  <path d="M 560 210 Q 450 230 360 210" stroke="#f87171" fill="none" marker-end="url(#cbA)"/>

  <defs>
    <marker id="cbA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#f87171"/></marker>
    <marker id="cbB" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#fbbf24"/></marker>
    <marker id="cbC" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#34d399"/></marker>
  </defs>
</svg>
<div class="caption">The circuit breaker oscillates between closed (normal), open (failing fast), and half-open (testing).</div>
</div>

<div class="simulation">
  <div class="sim-title">Try it: drive the breaker through its three states</div>
  <div class="sim-desc">Toggle the downstream's health and send calls. Watch the breaker count failures, open, time out, and probe in half-open.</div>
  <div class="sim-canvas" id="cb-canvas">
    <svg viewBox="0 0 700 220" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:700px;display:block;margin:auto" id="cb-svg"></svg>
  </div>
  <div class="sim-controls">
    <button class="sim-btn primary" onclick="cbCall()">Call downstream</button>
    <button class="sim-btn" onclick="cbBurst(10)">Send 10 calls</button>
    <span class="sim-toggle"><label><input type="checkbox" id="cb-down" onchange="cbToggle(this.checked)"> Downstream broken</label></span>
    <span class="sim-stat"><span class="lbl">State</span><span class="val" id="cb-state-val">CLOSED</span></span>
    <span class="sim-stat warn"><span class="lbl">Failures</span><span class="val" id="cb-fails">0</span></span>
    <button class="sim-btn" onclick="cbReset()">Reset</button>
  </div>
</div>
<script>
(function(){
  const THRESHOLD = 3, OPEN_MS = 4000;
  const state = { state: 'CLOSED', fails: 0, openedAt: 0, broken: false, halfOpenProbed: false };
  function render(){
    const svg = document.getElementById('cb-svg');
    const stateColor = state.state === 'CLOSED' ? '#34d399' : state.state === 'OPEN' ? '#f87171' : '#fbbf24';
    let html = '';
    html += '<rect x="50" y="60" width="120" height="80" rx="10" fill="#11141b" stroke="#7c5cff" stroke-width="2"/>';
    html += '<text x="110" y="95" text-anchor="middle" fill="#e7ecf3" font-size="13" font-weight="700">Service</text>';
    html += '<text x="110" y="115" text-anchor="middle" fill="#9aa3b2" font-size="11">caller</text>';
    html += '<rect x="240" y="60" width="160" height="80" rx="10" fill="#11141b" stroke="'+stateColor+'" stroke-width="3"/>';
    html += '<text x="320" y="92" text-anchor="middle" fill="'+stateColor+'" font-size="14" font-weight="700">'+state.state+'</text>';
    html += '<text x="320" y="112" text-anchor="middle" fill="#9aa3b2" font-size="11">circuit breaker</text>';
    html += '<text x="320" y="130" text-anchor="middle" fill="#9aa3b2" font-size="10">fails: '+state.fails+'/'+THRESHOLD+'</text>';
    const downColor = state.broken ? '#f87171' : '#34d399';
    html += '<rect x="470" y="60" width="180" height="80" rx="10" fill="#11141b" stroke="'+downColor+'" stroke-width="2"/>';
    html += '<text x="560" y="92" text-anchor="middle" fill="'+downColor+'" font-size="13" font-weight="700">Downstream '+(state.broken?'✗':'✓')+'</text>';
    html += '<text x="560" y="112" text-anchor="middle" fill="#9aa3b2" font-size="11">'+(state.broken?'broken':'healthy')+'</text>';
    const lineColor = state.state === 'OPEN' ? '#f87171' : stateColor;
    html += '<line x1="170" y1="100" x2="240" y2="100" stroke="'+lineColor+'" stroke-width="2"' + (state.state === 'OPEN' ? ' stroke-dasharray="6 4"' : '') + '/>';
    html += '<line x1="400" y1="100" x2="470" y2="100" stroke="'+lineColor+'" stroke-width="2"' + (state.state === 'OPEN' ? ' stroke-dasharray="6 4"' : '') + '/>';
    html += '<text x="350" y="180" text-anchor="middle" fill="#9aa3b2" font-size="12">Last: <tspan id="cb-last-r" font-family="JetBrains Mono,monospace" fill="'+stateColor+'">' + (state.last || '-') + '</tspan></text>';
    svg.innerHTML = html;
    document.getElementById('cb-state-val').textContent = state.state;
    document.getElementById('cb-fails').textContent = state.fails;
  }
  window.cbCall = ()=>{
    const now = Date.now();
    if(state.state === 'OPEN'){
      if(now - state.openedAt >= OPEN_MS){
        state.state = 'HALF_OPEN'; state.halfOpenProbed = false;
      } else {
        state.last = 'rejected (OPEN, fail-fast)';
        render(); return;
      }
    }
    if(state.state === 'HALF_OPEN' && state.halfOpenProbed){
      state.last = 'rejected (probing)';
      render(); return;
    }
    if(state.state === 'HALF_OPEN') state.halfOpenProbed = true;
    setTimeout(()=>{
      const ok = !state.broken;
      if(ok){
        state.last = 'success ✓';
        if(state.state === 'HALF_OPEN'){ state.state = 'CLOSED'; state.fails = 0; }
        else state.fails = Math.max(0, state.fails-1);
      } else {
        state.last = 'failure ✗';
        if(state.state === 'HALF_OPEN'){
          state.state = 'OPEN'; state.openedAt = Date.now(); state.halfOpenProbed = false;
        } else {
          state.fails++;
          if(state.fails >= THRESHOLD){ state.state = 'OPEN'; state.openedAt = Date.now(); }
        }
      }
      render();
    }, 250);
  };
  window.cbBurst = (n)=>{ for(let i=0;i<n;i++) setTimeout(cbCall, i*350); };
  window.cbToggle = (b)=>{ state.broken = b; render(); };
  window.cbReset = ()=>{ state.state='CLOSED'; state.fails=0; state.openedAt=0; state.halfOpenProbed=false; state.last=''; render(); };
  setInterval(()=>{
    if(state.state === 'OPEN' && Date.now() - state.openedAt >= OPEN_MS){
      state.state = 'HALF_OPEN'; state.halfOpenProbed = false;
      state.last = 'timeout → HALF_OPEN';
      render();
    }
  }, 500);
  render();
})();
</script>

<h2>Tuning</h2>
<ul>
<li><strong>Failure threshold:</strong> N failures in M seconds before opening. Too aggressive → flickers; too lax → cascade.</li>
<li><strong>Open duration:</strong> how long to stay open before testing. Long enough for the downstream to recover; short enough to test recovery promptly.</li>
<li><strong>Half-open allowance:</strong> how many test calls to send.</li>
</ul>

<h2>Pair with fallbacks</h2>
<p>When the breaker is open, what does your service return? Three options:</p>
<ul>
<li><strong>Fail fast.</strong> Return an error. Acceptable for non-critical paths.</li>
<li><strong>Cached response.</strong> Show stale data. Better than nothing for read-heavy paths.</li>
<li><strong>Default value.</strong> A reasonable placeholder (zero items in cart, default avatar).</li>
</ul>

<div class="callout tip">
<strong>Hystrix and successors</strong>
Netflix's Hystrix popularized the circuit breaker. It is now in maintenance mode. Modern alternatives: resilience4j (Java), Polly (.NET), Failsafe (Java). Service meshes like Istio do it at the proxy level.
</div>

<h2>Bulkhead pattern (worth pairing)</h2>
<p>Isolate resources so one slow dependency can't drain everything. Allocate separate thread pools or connection pools per downstream. If service B exhausts its pool, A's pool to service C is unaffected. Often deployed alongside circuit breakers.</p>

<p>Circuit breakers prevent cascading failure. They're not magic; they're an explicit choice to fail fast when something is sick. Combined with retries, timeouts, and bulkheads, they keep your system robust under partial failure.</p>
"""
}

TOPICS["saga-pattern"] = {
    "summary": "When a transaction spans multiple services, you can't use a single ACID transaction. The saga pattern coordinates the sequence and provides compensation steps for rollback.",
    "keywords": "saga pattern distributed transaction compensation choreography orchestration",
    "body": """
<h2>The distributed transaction problem</h2>
<p>You're processing an order. You need to: charge the customer, reserve inventory, schedule shipping, send a confirmation email. Each lives in a different service with its own database. There is no single ACID transaction across them.</p>
<p>Two-phase commit (2PC) tries to coordinate, but it locks resources, slows everything down, and breaks horribly under partition. Most modern systems avoid it.</p>
<p>The saga pattern is the practical alternative.</p>

<h2>The idea</h2>
<p>Break the long transaction into a sequence of local transactions. Each step does something and emits an event. The next step listens, does its thing, emits an event. If any step fails, run compensating transactions to undo the work done so far.</p>

<h2>Two flavors</h2>
<p><strong>Choreographed saga.</strong> No central coordinator. Each service listens for events and reacts. Pure event-driven. Pros: decentralized, no single point of failure. Cons: hard to see the full flow; debugging is painful.</p>
<p><strong>Orchestrated saga.</strong> A central orchestrator (Temporal, Camunda, AWS Step Functions, or a custom service) tells each step what to do. Pros: clear flow, easier to debug, easier to add new steps. Cons: orchestrator becomes a critical service.</p>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <text x="350" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">SAGA WITH COMPENSATION</text>

  <rect x="40" y="80" width="120" height="40" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="100" y="105" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Charge card ✓</text>

  <rect x="190" y="80" width="120" height="40" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="250" y="105" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Reserve stock ✓</text>

  <rect x="340" y="80" width="120" height="40" rx="6" fill="#11141b" stroke="#f87171"/>
  <text x="400" y="105" text-anchor="middle" fill="#f87171" font-family="Inter,sans-serif" font-size="12">Ship order ✗</text>

  <rect x="490" y="80" width="120" height="40" rx="6" fill="#161a23" stroke="#6b7280"/>
  <text x="550" y="105" text-anchor="middle" fill="#6b7280" font-family="Inter,sans-serif" font-size="12">Send email</text>

  <line x1="160" y1="100" x2="190" y2="100" stroke="#34d399" marker-end="url(#sgA)"/>
  <line x1="310" y1="100" x2="340" y2="100" stroke="#34d399" marker-end="url(#sgA)"/>

  <text x="350" y="155" text-anchor="middle" fill="#fbbf24" font-family="Inter,sans-serif" font-size="12" font-weight="700">step 3 fails → run compensations →</text>

  <rect x="40" y="180" width="120" height="40" rx="6" fill="#11141b" stroke="#fbbf24"/>
  <text x="100" y="205" text-anchor="middle" fill="#fbbf24" font-family="Inter,sans-serif" font-size="12">Refund card</text>

  <rect x="190" y="180" width="120" height="40" rx="6" fill="#11141b" stroke="#fbbf24"/>
  <text x="250" y="205" text-anchor="middle" fill="#fbbf24" font-family="Inter,sans-serif" font-size="12">Release stock</text>

  <rect x="340" y="180" width="120" height="40" rx="6" fill="#161a23" stroke="#6b7280"/>
  <text x="400" y="205" text-anchor="middle" fill="#6b7280" font-family="Inter,sans-serif" font-size="12">(nothing to undo)</text>

  <line x1="310" y1="200" x2="160" y2="200" stroke="#fbbf24" marker-end="url(#sgB)"/>

  <defs>
    <marker id="sgA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#34d399"/></marker>
    <marker id="sgB" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#fbbf24"/></marker>
  </defs>
</svg>
<div class="caption">If a step fails, run compensations in reverse to undo the previous successful steps.</div>
</div>

<h2>Designing compensations</h2>
<p>Each step needs an inverse. "Charge card" is undone by "refund card". "Reserve stock" by "release stock". "Send email" by, well, you can't unsend an email. Some actions have no real inverse; the saga has to either tolerate them or only do them at the very end.</p>
<p>Compensations are not free transactions. A refund is not exactly a charge in reverse (fees, banking timing). The saga reaches a consistent end state, but not necessarily the original state.</p>

<div class="callout warn">
<strong>Idempotency is mandatory</strong>
Steps and compensations might be retried. They must be idempotent. Charging the card twice or refunding twice is exactly the kind of bug that ruins trust.
</div>

<h2>When to use sagas</h2>
<ul>
<li>Multi-service business processes with clear failure semantics.</li>
<li>Anywhere you'd previously have reached for a distributed transaction.</li>
</ul>
<p>When not to: simple CRUD, single-service work, anything truly atomic. Don't fan out a tiny operation just to use a saga.</p>

<h2>Tools</h2>
<p>Temporal is the most popular orchestration platform today. It handles retries, timeouts, state, and resumption out of the box. AWS Step Functions for AWS-native shops. Camunda for BPMN-style workflows. For choreographed sagas, plain Kafka with careful event design.</p>

<p>Sagas trade ACID for eventual consistency with explicit compensation. They're a heavier mental model than transactions but the only realistic option in distributed systems. Design the steps and compensations together; that's where the bugs hide.</p>
"""
}
