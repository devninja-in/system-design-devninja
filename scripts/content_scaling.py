TOPICS = {}

TOPICS["horizontal-vertical-scaling"] = {
    "summary": "Scaling vertically means a bigger machine. Scaling horizontally means more machines. Both are valid, both have limits. Modern systems lean horizontal because there is no biggest machine.",
    "keywords": "scaling vertical horizontal scale up scale out",
    "body": """
<h2>The two ways to handle more load</h2>
<p>When your single server can no longer keep up, you have exactly two options. Make the server bigger (vertical scaling, also called scale up). Or add more servers (horizontal scaling, also called scale out).</p>
<p>That's it. Every other technique you will read about (load balancing, sharding, replication) is in service of one of these two strategies.</p>

<h2>Vertical scaling</h2>
<p>You take your existing server and upgrade. More CPU. More RAM. Faster disk. Your code does not change. The application is unaware. The database, the cache, the API server, all just get more headroom.</p>
<p><strong>Pros:</strong> simple. No code changes. No new failure modes. The pre-cloud default.</p>
<p><strong>Cons:</strong> there is a ceiling. The biggest single machine in AWS is finite. And expensive (nonlinear cost; doubling capacity often more than doubles the price). Single point of failure: if the one big box dies, you are completely down.</p>

<h2>Horizontal scaling</h2>
<p>You run many servers in parallel, each handling a fraction of the load. A load balancer distributes incoming requests. Need more capacity? Spin up another server. Done.</p>
<p><strong>Pros:</strong> no upper limit (or very high one). Resilient: lose one server, the others keep going. Often cheaper at scale.</p>
<p><strong>Cons:</strong> your application must support it. Stateless servers (covered later) are easy. Anything with shared state (sessions, in-memory caches, sticky data) needs work to scale horizontally.</p>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <text x="180" y="30" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="14" font-weight="700">VERTICAL — bigger box</text>

  <rect x="120" y="80" width="120" height="60" rx="8" fill="#11141b" stroke="#7c5cff"/>
  <text x="180" y="115" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="14">2 CPU · 8 GB</text>

  <text x="180" y="170" text-anchor="middle" fill="#6b7280">↓</text>

  <rect x="80" y="180" width="200" height="80" rx="8" fill="#11141b" stroke="#7c5cff" stroke-width="2"/>
  <text x="180" y="225" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="14">32 CPU · 128 GB</text>

  <text x="520" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">HORIZONTAL — more boxes</text>

  <rect x="450" y="80" width="60" height="50" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="480" y="110" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">srv 1</text>
  <rect x="520" y="80" width="60" height="50" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="550" y="110" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">srv 2</text>

  <text x="520" y="160" text-anchor="middle" fill="#6b7280">↓</text>

  <rect x="380" y="180" width="60" height="50" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="410" y="210" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">srv 1</text>
  <rect x="450" y="180" width="60" height="50" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="480" y="210" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">srv 2</text>
  <rect x="520" y="180" width="60" height="50" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="550" y="210" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">srv 3</text>
  <rect x="590" y="180" width="60" height="50" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="620" y="210" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">srv 4</text>
</svg>
<div class="caption">Vertical adds capacity to one machine. Horizontal adds more machines.</div>
</div>

<div class="simulation">
  <div class="sim-title">Try it: cost vs throughput, scale up vs out</div>
  <div class="sim-desc">Slide the load up. Watch how vertical hits a ceiling and gets pricey, while horizontal grows linearly. The break-even is where the senior decision happens.</div>
  <div class="sim-canvas">
    <div style="display:flex;gap:14px;flex-wrap:wrap;align-items:center">
      <div class="sim-slider" style="min-width:260px">Required QPS: <span id="hv-q-v">1000</span><input type="range" min="100" max="20000" step="100" value="1000" id="hv-q" oninput="hvCalc()"></div>
    </div>
    <div style="display:flex;gap:14px;flex-wrap:wrap;margin-top:10px">
      <span class="sim-stat warn"><span class="lbl">Vertical (1 box)</span><span class="val" id="hv-v">-</span></span>
      <span class="sim-stat good"><span class="lbl">Horizontal (N boxes)</span><span class="val" id="hv-h">-</span></span>
      <span class="sim-stat"><span class="lbl">Recommendation</span><span class="val" id="hv-rec">-</span></span>
    </div>
  </div>
</div>
<script>
(function(){
  window.hvCalc = ()=>{
    const q = parseInt(document.getElementById('hv-q').value);
    document.getElementById('hv-q-v').textContent = q;
    // Vertical: 100/QPS-per-$, but cost grows quadratically past 5000 QPS, ceiling at 10000 QPS
    let vCost;
    if(q > 10000){ vCost = 'NOT POSSIBLE'; }
    else if(q > 5000){ vCost = '$'+Math.round(q * (0.5 + (q-5000)/5000 * 2))+' /mo'; }
    else { vCost = '$'+Math.round(q * 0.5)+' /mo'; }
    // Horizontal: $0.4 per QPS, linear, plus $200 LB overhead
    const hCost = '$'+Math.round(q * 0.4 + 200)+' /mo, '+Math.ceil(q/500)+' boxes';
    document.getElementById('hv-v').textContent = vCost;
    document.getElementById('hv-h').textContent = hCost;
    let rec;
    if(q <= 1500) rec = 'vertical: simpler, cheaper';
    else if(q <= 10000) rec = 'horizontal: stateless + LB';
    else rec = 'horizontal mandatory';
    document.getElementById('hv-rec').textContent = rec;
  };
  hvCalc();
})();
</script>

<h2>The reality: most systems do both</h2>
<p>Even the most horizontal system has servers that are individually beefy. A typical setup: vertical-scale each node to a sensible size (say 8-16 cores, 32-64 GB), then horizontally scale by adding more of those nodes. The vertical helps avoid coordination overhead from too many tiny nodes; the horizontal removes the ceiling.</p>
<p>Databases are an interesting middle ground. Postgres scales vertically by default, with read replicas adding horizontal read scale. To horizontally scale writes, you shard. Each shard is itself a vertically scaled instance with its own replicas. Layered.</p>

<h2>Stateless services: the prerequisite for horizontal</h2>
<p>If your service stores state in memory (sessions, caches, counters) and that state is unique to each server, horizontal scaling breaks. Server A holds your session. The load balancer sends your next request to server B. You appear logged out.</p>
<p>The fix: pull state out of the application servers and into shared infrastructure (Redis for sessions, distributed cache for cached data, database for everything else). Now any server can serve any request.</p>

<div class="callout tip">
<strong>The right starting point</strong>
Greenfield application? Build it stateless from day one. The cost is small upfront and saves a painful refactor when traffic grows. Existing monolith with state? Plan a migration toward stateless before the urgency forces a bad rewrite.
</div>

<h2>Auto-scaling</h2>
<p>The cloud lets you horizontally scale automatically. Set rules: when CPU is over 70% for 5 minutes, add a server. When CPU is under 30% for 10 minutes, remove one. AWS Auto Scaling Groups, Kubernetes HPA, GCP Managed Instance Groups all do this.</p>
<p>Auto-scaling sounds magic. It is mostly fine, but watch for: scale-up lag (it takes minutes to spin up a new server), thundering herd (everyone scales out at the same time), and autoscaler oscillation (scale up, scale down, repeat). Tune carefully.</p>

<h2>The senior choice</h2>
<p>Vertical first when the problem is simple and the load is moderate. It buys time. Horizontal when you cross the price-performance break-even or need redundancy more than raw power. Most production systems eventually use both, with the proportion shifting horizontal as the system matures.</p>
"""
}

TOPICS["load-balancing"] = {
    "summary": "A load balancer is the traffic cop of your system. It spreads requests across servers, hides failed servers, and is the place you implement most cross-cutting concerns. Critical, often invisible.",
    "keywords": "load balancer L4 L7 round robin least connections nginx haproxy",
    "body": """
<h2>What a load balancer does</h2>
<p>A load balancer sits in front of your application servers. Every client request hits the LB first; the LB picks a healthy server and forwards the request. To the client, it looks like there is one big server. Behind the scenes, work is distributed.</p>
<p>Three jobs:</p>
<ol>
<li><strong>Distribute load.</strong> Spread requests so no server is overwhelmed.</li>
<li><strong>Health check.</strong> If a server fails, stop sending it traffic.</li>
<li><strong>Cross-cutting concerns.</strong> SSL termination, rate limiting, request logging.</li>
</ol>

<h2>L4 vs L7 load balancers</h2>
<p>The difference is where in the network stack the LB looks at traffic.</p>
<p><strong>L4 (transport layer).</strong> Operates on TCP/UDP. Looks at IP addresses and ports. Fast, simple, but doesn't understand HTTP. Examples: AWS NLB, HAProxy in TCP mode.</p>
<p><strong>L7 (application layer).</strong> Operates on HTTP. Sees URLs, headers, cookies. Can route based on path or hostname, do SSL termination, content-based routing. Heavier than L4 but vastly more flexible. Examples: NGINX, Envoy, AWS ALB, HAProxy in HTTP mode.</p>
<p>Modern systems usually use L7 for everything except very high-throughput TCP traffic.</p>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <circle cx="80" cy="140" r="22" fill="none" stroke="#7c5cff" stroke-width="2"/>
  <text x="80" y="180" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">clients</text>

  <rect x="200" y="115" width="140" height="50" rx="8" fill="#11141b" stroke="#22d3ee" stroke-width="2"/>
  <text x="270" y="135" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="13" font-weight="700">Load Balancer</text>
  <text x="270" y="153" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">health checks · routing</text>

  <rect x="430" y="60" width="140" height="40" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="500" y="85" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">server 1 ✓</text>

  <rect x="430" y="115" width="140" height="40" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="500" y="140" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">server 2 ✓</text>

  <rect x="430" y="170" width="140" height="40" rx="6" fill="#11141b" stroke="#f87171"/>
  <text x="500" y="195" text-anchor="middle" fill="#f87171" font-family="Inter,sans-serif" font-size="12">server 3 ✗</text>

  <rect x="430" y="225" width="140" height="40" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="500" y="250" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">server 4 ✓</text>

  <line x1="102" y1="140" x2="200" y2="140" stroke="#6b7280" stroke-width="1.5"/>
  <line x1="340" y1="135" x2="430" y2="80" stroke="#22d3ee" stroke-width="1.5" marker-end="url(#lbA)"/>
  <line x1="340" y1="140" x2="430" y2="135" stroke="#22d3ee" stroke-width="1.5" marker-end="url(#lbA)"/>
  <line x1="340" y1="155" x2="430" y2="190" stroke="#f87171" stroke-width="1" stroke-dasharray="4 4"/>
  <line x1="340" y1="160" x2="430" y2="245" stroke="#22d3ee" stroke-width="1.5" marker-end="url(#lbA)"/>

  <defs><marker id="lbA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#22d3ee"/></marker></defs>
</svg>
<div class="caption">A load balancer routes around failed servers and spreads traffic across the healthy ones.</div>
</div>

<h2>Routing algorithms</h2>
<table>
<tr><th>Algorithm</th><th>How it picks</th><th>When to use</th></tr>
<tr><td>Round robin</td><td>Cycle through servers in order</td><td>Simple, default, fine when servers are equal</td></tr>
<tr><td>Least connections</td><td>Server with fewest active connections</td><td>When request times vary widely</td></tr>
<tr><td>Weighted</td><td>Round robin with weights for bigger servers</td><td>Heterogeneous fleet</td></tr>
<tr><td>IP hash</td><td>Hash of client IP picks server</td><td>Sticky sessions without cookies</td></tr>
<tr><td>Least response time</td><td>Fastest-responding server</td><td>Mixed performance servers</td></tr>
<tr><td>Consistent hash</td><td>Hash of request key</td><td>Cache affinity, stateful systems</td></tr>
</table>

<div class="simulation">
  <div class="sim-title">Try it: watch routing algorithms in action</div>
  <div class="sim-desc">Switch between round robin, least connections, and random. Send a burst of requests with varying durations and see how loads end up.</div>
  <div class="sim-canvas" id="lb-canvas">
    <svg viewBox="0 0 700 240" id="lb-svg" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:700px;display:block;margin:auto"></svg>
  </div>
  <div class="sim-controls">
    <button class="sim-btn primary" id="lb-rr" onclick="lbSetAlgo('rr')">Round Robin</button>
    <button class="sim-btn" id="lb-lc" onclick="lbSetAlgo('lc')">Least Connections</button>
    <button class="sim-btn" id="lb-rand" onclick="lbSetAlgo('rand')">Random</button>
    <button class="sim-btn" onclick="lbBurst(20)">Send 20 requests</button>
    <button class="sim-btn" onclick="lbBurst(50)">Send 50 requests</button>
    <button class="sim-btn" onclick="lbReset()">Reset</button>
  </div>
</div>
<script>
(function(){
  const state = { algo: 'rr', rrIdx: 0, servers: [], reqId: 0 };
  function init(){ state.servers = [
    {id:1, active:0, total:0, cap:5},
    {id:2, active:0, total:0, cap:5},
    {id:3, active:0, total:0, cap:5},
    {id:4, active:0, total:0, cap:5},
  ]; }
  function pick(){
    if(state.algo==='rr'){ const s = state.servers[state.rrIdx % state.servers.length]; state.rrIdx++; return s; }
    if(state.algo==='lc'){ return state.servers.slice().sort((a,b)=>a.active-b.active)[0]; }
    return state.servers[Math.floor(Math.random()*state.servers.length)];
  }
  function render(){
    const svg = document.getElementById('lb-svg');
    let html = '<rect x="20" y="100" width="120" height="40" rx="8" fill="#11141b" stroke="#22d3ee" stroke-width="2"/>';
    html += '<text x="80" y="125" text-anchor="middle" fill="#22d3ee" font-size="13" font-weight="700">Load Balancer</text>';
    state.servers.forEach((s,i)=>{
      const y = 30 + i*50;
      const loadPct = Math.min(s.active / s.cap, 1);
      const color = loadPct > 0.8 ? '#f87171' : loadPct > 0.5 ? '#fbbf24' : '#34d399';
      html += '<rect x="200" y="'+y+'" width="200" height="36" rx="6" fill="#11141b" stroke="'+color+'" stroke-width="2"/>';
      html += '<text x="220" y="'+(y+22)+'" fill="#e7ecf3" font-size="12" font-weight="600">Server '+s.id+'</text>';
      html += '<rect x="280" y="'+(y+10)+'" width="100" height="16" rx="3" fill="#1f2430"/>';
      html += '<rect x="280" y="'+(y+10)+'" width="'+(loadPct*100)+'" height="16" rx="3" fill="'+color+'"/>';
      html += '<text x="330" y="'+(y+22)+'" text-anchor="middle" fill="#fff" font-size="11" font-weight="700">'+s.active+'/'+s.cap+'</text>';
      html += '<text x="430" y="'+(y+22)+'" fill="#9aa3b2" font-size="11" font-family="JetBrains Mono">total: '+s.total+'</text>';
      html += '<line x1="140" y1="120" x2="200" y2="'+(y+18)+'" stroke="#3a3f4b" stroke-width="1"/>';
    });
    svg.innerHTML = html;
    document.getElementById('lb-rr').classList.toggle('primary', state.algo==='rr');
    document.getElementById('lb-lc').classList.toggle('primary', state.algo==='lc');
    document.getElementById('lb-rand').classList.toggle('primary', state.algo==='rand');
  }
  function sendOne(){
    const s = pick();
    s.active++; s.total++;
    render();
    const dur = 600 + Math.random()*2400;
    setTimeout(()=>{ s.active = Math.max(0, s.active-1); render(); }, dur);
  }
  window.lbSetAlgo = (a)=>{ state.algo = a; state.rrIdx = 0; render(); };
  window.lbBurst = (n)=>{ for(let i=0;i<n;i++) setTimeout(sendOne, i*60); };
  window.lbReset = ()=>{ init(); state.rrIdx=0; render(); };
  init(); render();
})();
</script>

<h2>Health checks</h2>
<p>Health checks are how the LB knows which servers are alive. Two flavors:</p>
<ul>
<li><strong>Active.</strong> LB pings each server every few seconds (often <code>GET /health</code>). If it fails N times in a row, server is marked unhealthy.</li>
<li><strong>Passive.</strong> LB watches actual traffic. Too many failures or timeouts → server pulled.</li>
</ul>
<p>Make your health endpoint deep enough to detect real problems (DB connection works, dependencies reachable) but shallow enough to be fast. A common mistake is making the health check itself fail under load, taking down healthy servers.</p>

<h2>SSL termination</h2>
<p>The LB decrypts HTTPS, talks plain HTTP to backend servers, then re-encrypts the response. Why? Each server doesn't need to do TLS, which is CPU-heavy. The LB has hardware acceleration. Centralized cert management.</p>
<p>Trade-off: traffic between LB and backend is plain text. Fine inside a private network; not fine across the internet.</p>

<h2>Sticky sessions</h2>
<p>Sometimes you need the same user to keep hitting the same backend server (in-memory session, websocket connection). Sticky sessions (session affinity) bind a user to one server, usually via a cookie.</p>
<p>Sticky sessions are a smell. They prevent free horizontal scaling and make rollouts harder. Prefer stateless services with shared session storage. Use stickiness only when you must (websockets, some legacy apps).</p>

<div class="callout warn">
<strong>The single point of failure</strong>
A single load balancer is itself a SPOF. Run them in pairs (active-passive or active-active) with health monitoring between them. Cloud LBs (AWS ELB, GCP LB) do this for you under the hood.
</div>

<h2>Where the LB fits</h2>
<p>Most production systems have multiple layers:</p>
<ol>
<li><strong>DNS / global LB:</strong> routes users to the nearest region.</li>
<li><strong>Edge LB:</strong> per-region public-facing LB. SSL termination, DDoS protection, public IP.</li>
<li><strong>Internal LB:</strong> in front of each service tier. L7 routing.</li>
</ol>
<p>Each layer has its own scaling and failure characteristics. Skip a layer at your peril.</p>
"""
}

TOPICS["reverse-proxy"] = {
    "summary": "A reverse proxy is the front door of your service. It hides what's behind it, terminates SSL, caches responses, and routes traffic. Often the most under-appreciated component in a system.",
    "keywords": "reverse proxy forward proxy nginx envoy gateway",
    "body": """
<h2>Reverse vs forward proxy</h2>
<p>The word "proxy" gets thrown around. There are two distinct kinds and they sit on opposite sides of the network.</p>
<p>A <strong>forward proxy</strong> sits between a client and the internet. The client knows about it. Used to filter outbound traffic, hide client IPs, or work around restrictions. Corporate firewalls, school networks, VPNs.</p>
<p>A <strong>reverse proxy</strong> sits between the internet and your servers. The client does not know about it. The client thinks it is talking to your application. The proxy forwards the request to the real server behind it.</p>
<p>System design discussions are almost always about reverse proxies. The forward kind is a network admin's concern.</p>

<h2>What a reverse proxy does for you</h2>
<ol>
<li><strong>Hides backend topology.</strong> Clients hit one address; you can have any number of servers behind it.</li>
<li><strong>SSL termination.</strong> Same as load balancer. Decrypt once, talk plain to backends.</li>
<li><strong>Caching.</strong> Cache popular responses at the proxy. Backend servers see less load.</li>
<li><strong>Compression.</strong> Gzip responses on the way out so clients download less.</li>
<li><strong>Rate limiting and abuse protection.</strong> First line of defense.</li>
<li><strong>Path-based routing.</strong> Send <code>/api</code> to the API tier, <code>/static</code> to the asset server, <code>/admin</code> to a separate cluster.</li>
<li><strong>Header injection.</strong> Add tracing headers, hide internal headers from clients.</li>
</ol>

<div class="diagram">
<svg viewBox="0 0 700 240" xmlns="http://www.w3.org/2000/svg">
  <circle cx="80" cy="120" r="22" fill="none" stroke="#7c5cff" stroke-width="2"/>
  <text x="80" y="160" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">internet</text>

  <rect x="200" y="95" width="160" height="50" rx="8" fill="#11141b" stroke="#22d3ee" stroke-width="2"/>
  <text x="280" y="115" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="13" font-weight="700">Reverse Proxy</text>
  <text x="280" y="133" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">SSL · cache · routing</text>

  <rect x="450" y="40" width="160" height="40" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="530" y="65" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="12">api.internal:3000</text>

  <rect x="450" y="100" width="160" height="40" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="530" y="125" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="12">static.internal:8080</text>

  <rect x="450" y="160" width="160" height="40" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="530" y="185" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="12">admin.internal:9000</text>

  <line x1="102" y1="120" x2="200" y2="120" stroke="#6b7280"/>
  <line x1="360" y1="115" x2="450" y2="60" stroke="#22d3ee" marker-end="url(#rpA)"/>
  <line x1="360" y1="120" x2="450" y2="120" stroke="#22d3ee" marker-end="url(#rpA)"/>
  <line x1="360" y1="125" x2="450" y2="180" stroke="#22d3ee" marker-end="url(#rpA)"/>

  <text x="280" y="200" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">/api/* → api server</text>
  <text x="280" y="215" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">/static/* → static</text>

  <defs><marker id="rpA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#22d3ee"/></marker></defs>
</svg>
<div class="caption">A reverse proxy fronts multiple internal services. The client sees one host.</div>
</div>

<h2>Reverse proxy vs load balancer vs API gateway</h2>
<p>People use these terms interchangeably. They overlap but are not the same.</p>
<ul>
<li><strong>Reverse proxy:</strong> the general concept. Sits in front of servers, forwards requests.</li>
<li><strong>Load balancer:</strong> a reverse proxy specialized in distributing load across many copies of the same service.</li>
<li><strong>API gateway:</strong> a reverse proxy specialized for API traffic. Adds auth, rate limits, schema validation, request transformation. We cover this in the microservices chapter.</li>
</ul>
<p>NGINX, Envoy, HAProxy can all play any of these roles depending on configuration.</p>

<h2>Common tools</h2>
<p><strong>NGINX.</strong> The workhorse. Fast, well-documented, runs anywhere. Default for static + reverse proxy.</p>
<p><strong>HAProxy.</strong> Excellent for high-performance L4/L7 load balancing.</p>
<p><strong>Envoy.</strong> Modern, used in service meshes. Strong observability, gRPC support, dynamic config.</p>
<p><strong>Traefik.</strong> Auto-discovery for containers. Popular in Kubernetes setups.</p>
<p><strong>Caddy.</strong> Automatic HTTPS via Let's Encrypt. Simple config.</p>

<div class="callout tip">
<strong>Run a reverse proxy even for one server</strong>
A reverse proxy in front of a single backend gives you SSL, gzip, header tweaks, request logging, and rate limits for almost no work. You will be glad you have it the first time you need to swap backends or add caching.
</div>

<h2>The X-Forwarded-For header</h2>
<p>Once you put a proxy in front, your backend sees the proxy's IP, not the client's. The proxy adds an <code>X-Forwarded-For</code> header containing the original client IP. Make sure your application reads it; otherwise all your audit logs say "request came from 127.0.0.1" forever. Bonus: validate this header lest someone spoof their IP.</p>
"""
}

TOPICS["cdn"] = {
    "summary": "A CDN (Content Delivery Network) caches your content at edge servers around the world. Users get content from the nearest edge instead of your origin. Cheaper, faster, more resilient.",
    "keywords": "CDN content delivery network edge cache cloudfront cloudflare",
    "body": """
<h2>The latency-of-light problem</h2>
<p>Light goes about 300,000 km/sec. Round-trip from New York to Sydney: roughly 200ms minimum, before any server even processes the request. If your origin server is in Virginia and your user is in Mumbai, every request pays this tax. Always.</p>
<p>A CDN moves your content closer to the user. Edge servers spread across hundreds of cities cache static assets. The user fetches from the nearest edge instead of the origin. Latency drops from 200ms to 20ms.</p>

<h2>What gets cached</h2>
<p>Anything that doesn't change per user, ideally with a long lifetime:</p>
<ul>
<li>Images, videos, JS bundles, CSS, fonts.</li>
<li>HTML for pages that are the same for all visitors (marketing sites, blog posts).</li>
<li>API responses for slowly-changing data (product catalog, public profiles).</li>
</ul>
<p>What does <em>not</em> get cached: per-user data (your inbox), real-time data (current stock prices), data with strong consistency requirements (account balance).</p>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <text x="350" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">CDN ARCHITECTURE</text>

  <ellipse cx="100" cy="130" rx="36" ry="20" fill="none" stroke="#7c5cff"/>
  <text x="100" y="135" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="11" font-weight="700">EU users</text>

  <ellipse cx="100" cy="200" rx="36" ry="20" fill="none" stroke="#7c5cff"/>
  <text x="100" y="205" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="11" font-weight="700">US users</text>

  <ellipse cx="100" cy="80" rx="36" ry="20" fill="none" stroke="#7c5cff"/>
  <text x="100" y="85" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="11" font-weight="700">APAC users</text>

  <rect x="220" y="60" width="100" height="40" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="270" y="85" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">edge SG</text>
  <rect x="220" y="115" width="100" height="40" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="270" y="140" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">edge FRA</text>
  <rect x="220" y="175" width="100" height="40" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="270" y="200" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">edge NYC</text>

  <line x1="136" y1="80" x2="220" y2="80" stroke="#6b7280"/>
  <line x1="136" y1="130" x2="220" y2="135" stroke="#6b7280"/>
  <line x1="136" y1="200" x2="220" y2="195" stroke="#6b7280"/>

  <rect x="500" y="115" width="160" height="50" rx="8" fill="#11141b" stroke="#22d3ee" stroke-width="2"/>
  <text x="580" y="135" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="13" font-weight="700">ORIGIN</text>
  <text x="580" y="153" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">your server</text>

  <line x1="320" y1="80" x2="500" y2="135" stroke="#6b7280" stroke-dasharray="3 3"/>
  <line x1="320" y1="135" x2="500" y2="135" stroke="#6b7280" stroke-dasharray="3 3"/>
  <line x1="320" y1="195" x2="500" y2="135" stroke="#6b7280" stroke-dasharray="3 3"/>

  <text x="410" y="245" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">cache miss → fetch from origin (rare)</text>
</svg>
<div class="caption">CDN edge servers absorb most traffic. The origin only sees cache misses.</div>
</div>

<div class="simulation">
  <div class="sim-title">Try it: simulate edge cache hits and misses</div>
  <div class="sim-desc">Send users from random regions. Watch the edge cache fill, miss to origin, and then start serving cheap fast hits. Latency drops as the cache warms.</div>
  <div class="sim-canvas">
    <div style="display:flex;gap:14px;flex-wrap:wrap">
      <span class="sim-stat"><span class="lbl">Requests</span><span class="val" id="cdn-r">0</span></span>
      <span class="sim-stat good"><span class="lbl">Edge hits</span><span class="val" id="cdn-h">0</span></span>
      <span class="sim-stat warn"><span class="lbl">Origin misses</span><span class="val" id="cdn-m">0</span></span>
      <span class="sim-stat"><span class="lbl">Hit rate</span><span class="val" id="cdn-hr">-</span></span>
      <span class="sim-stat"><span class="lbl">Avg latency</span><span class="val" id="cdn-l">-</span></span>
    </div>
    <div id="cdn-canvas" style="margin-top:14px;display:grid;grid-template-columns:repeat(3,1fr);gap:8px"></div>
  </div>
  <div class="sim-controls">
    <button class="sim-btn primary" onclick="cdnReq(20)">Send 20 requests</button>
    <button class="sim-btn" onclick="cdnReq(100)">Send 100 requests</button>
    <button class="sim-btn danger" onclick="cdnReset()">Purge all caches</button>
  </div>
</div>
<script>
(function(){
  const edges = [
    {name:'edge SG', latency:25, color:'#34d399', cache:new Set()},
    {name:'edge FRA', latency:30, color:'#22d3ee', cache:new Set()},
    {name:'edge NYC', latency:20, color:'#7c5cff', cache:new Set()}
  ];
  let total = 0, hits = 0, miss = 0, sumLat = 0;
  const assets = ['/style.css','/app.js','/logo.png','/hero.jpg','/font.woff2','/api/products'];
  function render(){
    const c = document.getElementById('cdn-canvas');
    c.innerHTML = edges.map(e=>'<div style="background:#0e1117;border:1px solid '+e.color+';border-radius:8px;padding:8px"><div style="color:'+e.color+';font-weight:700">'+e.name+'</div><div style="color:#9aa3b2;font-size:12px">'+e.cache.size+' cached / '+assets.length+'</div></div>').join('');
    document.getElementById('cdn-r').textContent = total;
    document.getElementById('cdn-h').textContent = hits;
    document.getElementById('cdn-m').textContent = miss;
    document.getElementById('cdn-hr').textContent = total ? Math.round(100*hits/total)+'%' : '-';
    document.getElementById('cdn-l').textContent = total ? Math.round(sumLat/total)+'ms' : '-';
  }
  window.cdnReq = (count)=>{
    for(let i=0;i<count;i++){
      const e = edges[Math.floor(Math.random()*edges.length)];
      const a = assets[Math.floor(Math.random()*assets.length)];
      total++;
      if(e.cache.has(a)){ hits++; sumLat += e.latency; }
      else{ miss++; e.cache.add(a); sumLat += e.latency + 180; }
    }
    render();
  };
  window.cdnReset = ()=>{ for(const e of edges) e.cache.clear(); total=0; hits=0; miss=0; sumLat=0; render(); };
  render();
})();
</script>

<h2>How a CDN actually works</h2>
<ol>
<li>User makes a request. DNS routes them to the nearest CDN edge.</li>
<li>Edge checks its cache. If hit, return immediately.</li>
<li>If miss, edge fetches from origin (or another regional cache), stores it, returns it.</li>
<li>Subsequent users at that edge get the cached copy.</li>
</ol>
<p>The cache lifetime is controlled by HTTP <code>Cache-Control</code> headers. <code>max-age=3600</code> means the edge can serve this for an hour without checking with origin.</p>

<h2>Push vs pull CDN</h2>
<p><strong>Pull (most common):</strong> the CDN fetches from your origin on first request. Lazy. Auto-updates when origin changes (after expiration).</p>
<p><strong>Push:</strong> you upload content to the CDN proactively. More control, used for video and large file distribution.</p>

<h2>Cache invalidation</h2>
<p>Phil Karlton's famous quote: there are only two hard things in computer science, cache invalidation and naming things. CDN edges may serve stale content for hours unless you invalidate. Three approaches:</p>
<ul>
<li><strong>TTL expiry.</strong> Set short TTLs and accept some staleness.</li>
<li><strong>Manual purge.</strong> When something changes, call the CDN API to evict that URL.</li>
<li><strong>Versioned URLs.</strong> Embed a hash in the URL (<code>app.4f8a2b.js</code>). New version, new URL, no invalidation needed. The standard for static assets.</li>
</ul>

<h2>Beyond static content</h2>
<p>Modern CDNs (Cloudflare, Fastly, AWS CloudFront with Lambda@Edge) run code at the edge. You can do auth, A/B testing, request transformation, even render full pages, all milliseconds from the user. This blurs the line between CDN and application server.</p>

<div class="callout tip">
<strong>The first thing to add when traffic grows</strong>
CDN should be the first piece of infrastructure you add as soon as you have global users. The latency win is huge, the cost is low (often cheaper than serving from origin), and the protection from traffic spikes is a bonus. Cloudflare's free tier is enough for most small sites.
</div>

<h2>What to remember</h2>
<p>A CDN reduces latency by serving from edges close to users, reduces cost by absorbing traffic before it hits your origin, and adds resilience because your origin can be down briefly while users still hit the cache. For any serious public-facing system, a CDN is not optional.</p>
"""
}
