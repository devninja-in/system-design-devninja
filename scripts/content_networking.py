TOPICS = {}

TOPICS["client-server-model"] = {
    "summary": "Almost every web system you will ever build is a client-server architecture. Understanding the roles, the boundary, and the cost of each round trip is the foundation everything else sits on.",
    "keywords": "client server architecture HTTP networking model",
    "body": """
<h2>The two halves of every system</h2>
<p>The client-server model splits a system into two roles. The client makes requests. The server answers them. This sounds obvious, but the implications run deep. Almost every architectural decision you will make traces back to this split.</p>
<p>The client is whatever the user touches. A browser, a mobile app, a desktop app, even another server acting as a client to a third service. Its job is to render an interface, capture user intent, and send it across the network. The client trusts nothing it has not verified itself.</p>
<p>The server lives somewhere else. It holds the source of truth: the database, the business logic, the authoritative state. It does not trust the client. Every request is a stranger that must prove its identity and intent.</p>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <rect x="60" y="80" width="160" height="120" rx="10" fill="#11141b" stroke="#7c5cff" stroke-width="2"/>
  <text x="140" y="110" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="14" font-weight="700">CLIENT</text>
  <text x="140" y="135" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Browser / Mobile</text>
  <text x="140" y="160" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">UI · Render · Validate</text>
  <text x="140" y="180" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">Cache · Local state</text>

  <rect x="480" y="80" width="160" height="120" rx="10" fill="#11141b" stroke="#22d3ee" stroke-width="2"/>
  <text x="560" y="110" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">SERVER</text>
  <text x="560" y="135" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Backend</text>
  <text x="560" y="160" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">Logic · Auth · Storage</text>
  <text x="560" y="180" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11">Source of truth</text>

  <line x1="220" y1="120" x2="480" y2="120" stroke="#22d3ee" stroke-width="2" marker-end="url(#arrow1)"/>
  <text x="350" y="112" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="12">Request</text>

  <line x1="480" y1="160" x2="220" y2="160" stroke="#7c5cff" stroke-width="2" marker-end="url(#arrow2)"/>
  <text x="350" y="180" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="12">Response</text>

  <text x="350" y="240" text-anchor="middle" fill="#6b7280" font-family="Inter,sans-serif" font-size="11">Network: latency · cost · failure</text>

  <defs>
    <marker id="arrow1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <path d="M0,0 L8,4 L0,8 z" fill="#22d3ee"/>
    </marker>
    <marker id="arrow2" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <path d="M0,0 L8,4 L0,8 z" fill="#7c5cff"/>
    </marker>
  </defs>
</svg>
<div class="caption">The client-server boundary. Every request crosses an unreliable network and pays in latency.</div>
</div>

<h2>The boundary is everything</h2>
<p>The line between client and server is the most expensive line in your system. Crossing it costs latency (often tens of milliseconds), can fail at any time, and exposes you to security threats. Senior engineers think hard about what crosses this line and how often.</p>
<p>Three rules I drill into every junior engineer:</p>
<ol>
<li><strong>Minimize round trips.</strong> A page that needs 50 sequential API calls will feel slow no matter how fast each call is. Batch, prefetch, or restructure.</li>
<li><strong>Never trust the client.</strong> Client-side validation is for UX. Server-side validation is for correctness and security. Both, always.</li>
<li><strong>Push computation to where the data lives.</strong> If you need to filter 10,000 records to 10, do it on the server, not by sending all 10,000 to the client.</li>
</ol>

<h2>Stateful vs stateless servers</h2>
<p>A stateful server remembers things between requests. Session state, in-memory caches, user-specific data. A stateless server does not. Each request brings everything the server needs to serve it.</p>
<p>Stateless wins in 99% of modern web architectures because it scales horizontally for free. Any server can serve any request, so a load balancer can route freely. State, when needed, lives in shared infrastructure: databases, caches, session stores. The "server" is stateless; the system as a whole has state, but in dedicated places.</p>

<h2>Variations on the theme</h2>
<p><strong>Peer-to-peer.</strong> No fixed server, every node is both client and server. BitTorrent, blockchain. Resilient but harder to coordinate.</p>
<p><strong>Push (server-initiated).</strong> Normally clients pull. WebSockets and Server-Sent Events let the server push, useful for real-time updates. We cover this in detail later.</p>
<p><strong>Backend for Frontend (BFF).</strong> A server that exists specifically to shape data for one type of client. The mobile BFF returns lighter payloads than the web BFF, even though both talk to the same downstream services.</p>

<div class="callout tip">
<strong>Where new engineers go wrong</strong>
Treating the network as if it's local memory. It is not. A network call is roughly a million times slower than a local function call and can fail. Code that loops over a list calling a remote API for each element is a textbook anti-pattern called the N+1 problem. Always batch.
</div>

<p>Once you internalize the client-server boundary as the most expensive thing in your design, you start making different decisions automatically. You batch. You cache. You design APIs to return more data per call. You think before each round trip. That is the mental model that scales with you.</p>
"""
}

TOPICS["http-https"] = {
    "summary": "HTTP is the lingua franca of the web. HTTPS adds encryption. Understanding methods, status codes, headers, and the TLS handshake will pay you back daily.",
    "keywords": "HTTP HTTPS TLS SSL methods status codes headers",
    "body": """
<h2>The protocol you talk every day</h2>
<p>Every time you open a webpage, every time your phone refreshes its email, every API call between two microservices, almost all of it goes over HTTP. It is a request-response protocol that runs over TCP. Simple in concept, full of subtleties in practice.</p>

<h2>The request, in three parts</h2>
<p>An HTTP request has three pieces:</p>
<ol>
<li><strong>A start line:</strong> the method, the path, and the version. <code>GET /users/42 HTTP/1.1</code></li>
<li><strong>Headers:</strong> metadata about the request. Authorization tokens, content type, caching hints, the user agent.</li>
<li><strong>An optional body:</strong> the payload, used for POST, PUT, PATCH. Often JSON.</li>
</ol>
<p>The response has the same shape: a status line (with the code), headers, and an optional body.</p>

<h2>The methods that matter</h2>
<table>
<tr><th>Method</th><th>Purpose</th><th>Idempotent?</th><th>Has body?</th></tr>
<tr><td>GET</td><td>Read a resource</td><td>Yes</td><td>No</td></tr>
<tr><td>POST</td><td>Create a new resource or trigger an action</td><td>No</td><td>Yes</td></tr>
<tr><td>PUT</td><td>Replace a resource entirely</td><td>Yes</td><td>Yes</td></tr>
<tr><td>PATCH</td><td>Partially update a resource</td><td>Sometimes</td><td>Yes</td></tr>
<tr><td>DELETE</td><td>Delete a resource</td><td>Yes</td><td>No</td></tr>
</table>
<p>Idempotent means: doing the same operation multiple times produces the same result. PUT-ing the same data twice leaves the same final state. POST-ing twice creates two records. This matters for retry logic, which we will return to.</p>

<h2>Status codes you should recognize on sight</h2>
<ul>
<li><strong>2xx success.</strong> 200 OK. 201 Created. 204 No Content.</li>
<li><strong>3xx redirection.</strong> 301 Permanent (browsers cache it). 302 Temporary. 304 Not Modified (cache hit).</li>
<li><strong>4xx client error.</strong> 400 Bad Request. 401 Unauthorized (you are not logged in). 403 Forbidden (you are logged in but not allowed). 404 Not Found. 409 Conflict. 429 Too Many Requests.</li>
<li><strong>5xx server error.</strong> 500 Internal Server Error. 502 Bad Gateway. 503 Service Unavailable. 504 Gateway Timeout.</li>
</ul>
<p>The 4xx vs 5xx distinction is critical. 4xx means the client did something wrong; do not retry without changing the request. 5xx means the server messed up; retrying may work.</p>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <text x="60" y="30" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12" font-weight="600">CLIENT</text>
  <text x="600" y="30" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12" font-weight="600">SERVER</text>
  <line x1="100" y1="40" x2="100" y2="260" stroke="#2a3142" stroke-width="1"/>
  <line x1="600" y1="40" x2="600" y2="260" stroke="#2a3142" stroke-width="1"/>

  <text x="350" y="70" text-anchor="middle" fill="#22d3ee" font-family="JetBrains Mono,monospace" font-size="13">→ POST /api/orders   { items: [...] }</text>
  <line x1="100" y1="80" x2="600" y2="80" stroke="#22d3ee" stroke-width="1.5" marker-end="url(#a1)"/>

  <text x="350" y="110" text-anchor="middle" fill="#7c5cff" font-family="JetBrains Mono,monospace" font-size="13">← 201 Created   { id: 4521 }</text>
  <line x1="600" y1="120" x2="100" y2="120" stroke="#7c5cff" stroke-width="1.5" marker-end="url(#a2)"/>

  <text x="350" y="150" text-anchor="middle" fill="#22d3ee" font-family="JetBrains Mono,monospace" font-size="13">→ GET /api/orders/4521</text>
  <line x1="100" y1="160" x2="600" y2="160" stroke="#22d3ee" stroke-width="1.5" marker-end="url(#a1)"/>

  <text x="350" y="190" text-anchor="middle" fill="#7c5cff" font-family="JetBrains Mono,monospace" font-size="13">← 200 OK   { id, items, total }</text>
  <line x1="600" y1="200" x2="100" y2="200" stroke="#7c5cff" stroke-width="1.5" marker-end="url(#a2)"/>

  <text x="350" y="230" text-anchor="middle" fill="#fbbf24" font-family="JetBrains Mono,monospace" font-size="13">← 429 Too Many Requests (after 1000 in a minute)</text>
  <line x1="600" y1="240" x2="100" y2="240" stroke="#fbbf24" stroke-width="1.5" marker-end="url(#a3)"/>

  <defs>
    <marker id="a1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#22d3ee"/></marker>
    <marker id="a2" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#7c5cff"/></marker>
    <marker id="a3" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#fbbf24"/></marker>
  </defs>
</svg>
<div class="caption">A typical HTTP exchange. Each line is a separate round trip. Each round trip costs latency.</div>
</div>

<h2>HTTPS: the same thing, with a coat of armor</h2>
<p>HTTP is plaintext. Anyone who can read the network packets can read your password. HTTPS wraps HTTP in TLS (Transport Layer Security). It does three things:</p>
<ol>
<li><strong>Encryption.</strong> Eavesdroppers see ciphertext. They cannot read your data.</li>
<li><strong>Authentication.</strong> The client verifies the server is who it claims to be, via a certificate signed by a trusted authority.</li>
<li><strong>Integrity.</strong> Any tampering with the data is detected.</li>
</ol>

<h3>The TLS handshake (simplified)</h3>
<ol>
<li>Client says hello, lists the cipher suites it can use.</li>
<li>Server responds with its certificate and chosen cipher.</li>
<li>Client verifies the certificate against trusted root CAs.</li>
<li>They use asymmetric crypto (RSA or ECDHE) to agree on a symmetric session key.</li>
<li>From here on, everything is encrypted with that fast symmetric key.</li>
</ol>
<p>The handshake adds 1-2 round trips before the first byte of data. TLS 1.3 cut that to one round trip and even zero in some resumption cases. Still, every new HTTPS connection has a cost. Connection pooling and keep-alive matter.</p>

<div class="simulation">
  <div class="sim-title">Try it: walk through a TLS handshake</div>
  <div class="sim-desc">Click "Next step" to advance through a real TLS 1.2 handshake. Watch the round trips pile up before the first byte of HTTP data flows.</div>
  <div class="sim-canvas">
    <svg id="tls-svg" viewBox="0 0 700 360" xmlns="http://www.w3.org/2000/svg" style="width:100%">
      <text x="80" y="22" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12" font-weight="600">CLIENT</text>
      <text x="600" y="22" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12" font-weight="600">SERVER</text>
      <line x1="100" y1="32" x2="100" y2="340" stroke="#2a3142" stroke-width="1"/>
      <line x1="600" y1="32" x2="600" y2="340" stroke="#2a3142" stroke-width="1"/>
      <g id="tls-steps"></g>
    </svg>
    <div style="margin-top:10px"><span class="sim-stat warn"><span class="lbl">Round trips so far</span><span class="val" id="tls-rtt">0</span></span> <span class="sim-stat"><span class="lbl">Step</span><span class="val" id="tls-step">0 / 6</span></span></div>
  </div>
  <div class="sim-controls">
    <button class="sim-btn primary" onclick="tlsNext()">Next step</button>
    <button class="sim-btn" onclick="tlsReset()">Reset</button>
  </div>
</div>
<script>
(function(){
  const steps = [
    {label:'ClientHello (cipher list, random)', dir:'right', color:'#22d3ee', y:60, rtt:0},
    {label:'ServerHello + Certificate + ServerKeyExchange', dir:'left', color:'#7c5cff', y:100, rtt:1},
    {label:'verify cert against root CA (local check)', dir:'self-l', color:'#9aa3b2', y:140, rtt:1},
    {label:'ClientKeyExchange + ChangeCipherSpec + Finished', dir:'right', color:'#22d3ee', y:180, rtt:1},
    {label:'ChangeCipherSpec + Finished', dir:'left', color:'#7c5cff', y:220, rtt:2},
    {label:'GET / HTTP/1.1 (now encrypted)', dir:'right', color:'#34d399', y:270, rtt:2}
  ];
  let i = 0;
  function render(){
    const g = document.getElementById('tls-steps');
    let svg = '';
    for(let k=0; k<i; k++){
      const s = steps[k];
      if(s.dir === 'self-l'){
        svg += '<rect x="40" y="'+(s.y-15)+'" width="140" height="22" rx="3" fill="#11141b" stroke="'+s.color+'"/>';
        svg += '<text x="110" y="'+s.y+'" text-anchor="middle" fill="'+s.color+'" font-family="Inter,sans-serif" font-size="11">'+s.label+'</text>';
      } else {
        const x1 = s.dir === 'right' ? 100 : 600;
        const x2 = s.dir === 'right' ? 600 : 100;
        svg += '<line x1="'+x1+'" y1="'+s.y+'" x2="'+x2+'" y2="'+s.y+'" stroke="'+s.color+'" stroke-width="1.5"/>';
        svg += '<polygon points="'+(x2-(s.dir==='right'?6:-6))+','+(s.y-4)+' '+x2+','+s.y+' '+(x2-(s.dir==='right'?6:-6))+','+(s.y+4)+'" fill="'+s.color+'"/>';
        svg += '<text x="350" y="'+(s.y-6)+'" text-anchor="middle" fill="'+s.color+'" font-family="JetBrains Mono,monospace" font-size="11">'+s.label+'</text>';
      }
    }
    g.innerHTML = svg;
    document.getElementById('tls-step').textContent = i+' / '+steps.length;
    document.getElementById('tls-rtt').textContent = i === 0 ? 0 : steps[i-1].rtt;
  }
  window.tlsNext = ()=>{ if(i < steps.length){ i++; render(); } };
  window.tlsReset = ()=>{ i = 0; render(); };
  render();
})();
</script>

<h2>HTTP versions: the headline differences</h2>
<p><strong>HTTP/1.1.</strong> Text-based, one request at a time per connection. Browsers open 6 connections per host to parallelize. Headers are huge and uncompressed.</p>
<p><strong>HTTP/2.</strong> Binary. Multiplexes many requests over one connection. Compresses headers (HPACK). Server can push resources before the client asks. Big improvement on TCP.</p>
<p><strong>HTTP/3.</strong> Same multiplexing as HTTP/2 but on QUIC, which runs on UDP. Avoids TCP's head-of-line blocking. Faster on lossy networks (mobile). Increasingly common in production.</p>

<div class="callout warn">
<strong>Don't roll your own crypto</strong>
TLS is hard. Subtle bugs become CVEs. Use a battle-tested library (OpenSSL, BoringSSL, your language's stdlib) and let your reverse proxy or load balancer terminate TLS for you.
</div>

<p>HTTP feels mundane until something breaks. Then knowing that 502 means upstream failure, that idempotent methods are safe to retry, and that a TLS handshake costs round trips will save you hours of debugging. Spend the time to get fluent with it.</p>
"""
}

TOPICS["rest-api-design"] = {
    "summary": "REST is a set of conventions for building HTTP APIs that are predictable, cacheable, and easy to evolve. Done well, a REST API feels like a well-organized filing cabinet. Done badly, it is a maze.",
    "keywords": "REST API design endpoints resources HTTP",
    "body": """
<h2>What REST actually is (and is not)</h2>
<p>REST stands for Representational State Transfer. Roy Fielding coined it in 2000. It is not a protocol, it is a set of architectural constraints that, when followed, give you APIs that are easy to consume, cache, and evolve. Most APIs that call themselves REST follow some of the rules. The fully strict version (HATEOAS, hypermedia) is rare in practice. What everyone means by REST today is "JSON over HTTP, organized around resources, using HTTP methods sensibly".</p>

<h2>The core ideas</h2>
<ol>
<li><strong>Resources.</strong> Everything is a resource: a user, an order, a comment. Each has a URL.</li>
<li><strong>Standard methods.</strong> Use GET to read, POST to create, PUT/PATCH to update, DELETE to delete. Do not invent verbs in the URL.</li>
<li><strong>Stateless.</strong> Each request carries everything needed. Servers do not remember sessions between calls; they look them up from a token.</li>
<li><strong>JSON representations.</strong> Resources are returned as JSON (mostly).</li>
<li><strong>Cacheable.</strong> Responses signal whether and how long they can be cached.</li>
</ol>

<h2>Designing the URL structure</h2>
<p>URLs name resources, not actions. Use nouns, plural, in lower case, with hyphens.</p>
<p><strong>Good:</strong></p>
<pre><code>GET    /users           list users
GET    /users/42        get user 42
POST   /users           create user
PATCH  /users/42        update user 42
DELETE /users/42        delete user 42

GET    /users/42/orders         list orders for user 42
GET    /orders/9911/items       items in order 9911</code></pre>
<p><strong>Avoid:</strong></p>
<pre><code>POST /getUser
GET  /createOrder?userId=42
POST /users/42/delete</code></pre>
<p>Verbs in URLs make APIs feel like RPC and are harder to evolve. Stick to nouns and let the HTTP method express the action.</p>

<div class="diagram">
<svg viewBox="0 0 700 240" xmlns="http://www.w3.org/2000/svg">
  <text x="350" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">RESOURCE-ORIENTED URLS</text>

  <rect x="40" y="60" width="620" height="40" rx="6" fill="#11141b" stroke="#7c5cff"/>
  <text x="60" y="86" fill="#7c5cff" font-family="JetBrains Mono,monospace" font-size="13">GET    /products/123/reviews</text>
  <text x="380" y="86" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">→ list of reviews for product 123</text>

  <rect x="40" y="110" width="620" height="40" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="60" y="136" fill="#22d3ee" font-family="JetBrains Mono,monospace" font-size="13">POST   /products/123/reviews</text>
  <text x="380" y="136" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">→ create a new review</text>

  <rect x="40" y="160" width="620" height="40" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="60" y="186" fill="#34d399" font-family="JetBrains Mono,monospace" font-size="13">PATCH  /reviews/9911</text>
  <text x="380" y="186" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">→ partially update review 9911</text>
</svg>
<div class="caption">Same noun (review), different methods. The URL identifies the resource, the method describes the action.</div>
</div>

<h2>Versioning</h2>
<p>APIs change. Clients out in the wild do not. You need a way to evolve without breaking them. Three common approaches:</p>
<ul>
<li><strong>URL versioning:</strong> <code>/v1/users</code>, <code>/v2/users</code>. Simplest. Easy to route.</li>
<li><strong>Header versioning:</strong> <code>Accept: application/vnd.myapi.v2+json</code>. Cleaner URLs but harder to test in a browser.</li>
<li><strong>Date-based:</strong> <code>X-API-Version: 2024-06-01</code> (Stripe style). Powerful but more work to maintain.</li>
</ul>
<p>Pick one and stick to it. URL versioning is fine for most teams.</p>

<h2>Pagination</h2>
<p>Never return unbounded lists. They will grow until they break. Three pagination styles:</p>
<ul>
<li><strong>Offset/limit:</strong> <code>?offset=100&limit=20</code>. Simple, but bad on large datasets and unstable when items shift.</li>
<li><strong>Cursor-based:</strong> <code>?cursor=eyJpZCI6Mzh9</code>. Stable, scales well. The standard for high-traffic APIs.</li>
<li><strong>Keyset:</strong> <code>?after_id=42&limit=20</code>. Like cursor, simpler shape, requires a stable sort.</li>
</ul>

<h2>Filtering, sorting, and sparse fields</h2>
<p>Common conventions:</p>
<ul>
<li><code>?status=active</code> filter</li>
<li><code>?sort=-created_at</code> sort by created_at descending</li>
<li><code>?fields=id,name,email</code> only return certain fields</li>
<li><code>?include=author,comments</code> sideload related resources</li>
</ul>
<p>These are not REST commandments, just common patterns. Whatever you choose, document it and stay consistent across endpoints.</p>

<h2>Error responses that help</h2>
<p>A 400 with no body is hostile. Always return a structured error.</p>
<pre><code>{
  "error": {
    "code": "validation_failed",
    "message": "Email is invalid",
    "field": "email",
    "trace_id": "abc-123"
  }
}</code></pre>
<p>Include a code (machine-readable), a message (human-readable), and a trace ID so support can find the request in logs.</p>

<div class="callout tip">
<strong>The smell test for an API</strong>
Read the URL alone, no docs. Can a stranger guess what it does? "DELETE /accounts/42/sessions/current" is obvious. "POST /api/handle" is not. Good APIs feel like they were designed to be read.
</div>

<h2>HATEOAS, briefly</h2>
<p>The strict REST original includes HATEOAS: each response embeds links to related resources, so the client navigates by following links rather than building URLs. Almost no production API does this fully. The exceptions (GitHub, PayPal partly) usually have very long-lived clients. For most teams, plain JSON with documented URLs is enough. Do not let HATEOAS guilt push you into over-engineering.</p>

<p>REST is mostly about discipline. Pick conventions, document them, apply them everywhere. The first ten endpoints set the precedent for the next thousand. Get them right.</p>
"""
}

TOPICS["grpc-graphql"] = {
    "summary": "REST has competition. gRPC trades human-readable JSON for blazing fast binary protobuf. GraphQL trades many small endpoints for one flexible query. Use the right tool for the job.",
    "keywords": "gRPC GraphQL protobuf RPC schema",
    "body": """
<h2>When REST is not enough</h2>
<p>REST became the default because it works, it's simple, and HTTP is everywhere. But there are two important cases where REST is not the best fit. Service-to-service calls inside a datacenter where you need raw speed. And client-driven queries where the shape of the data the client wants varies a lot. gRPC and GraphQL solve those, respectively.</p>

<h2>gRPC: the fast lane between services</h2>
<p>gRPC was built at Google, then open-sourced. It has three big ideas:</p>
<ol>
<li><strong>Protocol Buffers (protobuf).</strong> A binary format with a strict schema. Ten times smaller and faster to parse than JSON.</li>
<li><strong>Code generation.</strong> You define the API in a <code>.proto</code> file. The tooling generates strongly-typed client and server stubs in any language.</li>
<li><strong>HTTP/2.</strong> Built on top, so you get multiplexing, streaming, and bidirectional flows for free.</li>
</ol>

<h3>What a gRPC service looks like</h3>
<pre><code>// users.proto
service UserService {
  rpc GetUser (GetUserRequest) returns (User);
  rpc ListUsers (ListUsersRequest) returns (stream User);
}

message GetUserRequest { int64 id = 1; }
message User {
  int64 id = 1;
  string email = 2;
  string name = 3;
}</code></pre>
<p>From this single file, both the Go server and the Java client are generated. They share the contract. Drift is impossible.</p>

<h3>Where gRPC shines</h3>
<ul>
<li>Internal microservices that talk to each other heavily.</li>
<li>Cases where bandwidth or CPU matters (mobile clients, IoT).</li>
<li>Streaming use cases (server stream, client stream, bidirectional).</li>
</ul>

<h3>Where gRPC struggles</h3>
<ul>
<li>Browser clients (until grpc-web). HTTP/2 + protobuf is awkward in JS.</li>
<li>Public APIs. Developers expect JSON they can curl. Protobuf needs tooling.</li>
<li>Debugging. Wireshark sees gibberish. You need protobuf-aware tools.</li>
</ul>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <text x="180" y="30" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="14" font-weight="700">REST + JSON</text>

  <rect x="40" y="50" width="280" height="180" rx="8" fill="#11141b" stroke="#7c5cff"/>
  <text x="60" y="80" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Verbose, text</text>
  <text x="60" y="105" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="11">{"id":42,"name":"Ada"}</text>
  <text x="60" y="130" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">~ 24 bytes</text>
  <text x="60" y="160" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Schema in docs only</text>
  <text x="60" y="185" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Easy to debug</text>
  <text x="60" y="210" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Browser-friendly</text>

  <text x="520" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">gRPC + Protobuf</text>

  <rect x="380" y="50" width="280" height="180" rx="8" fill="#11141b" stroke="#22d3ee"/>
  <text x="400" y="80" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Compact, binary</text>
  <text x="400" y="105" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="11">0x08 0x2A 0x12 0x03 ...</text>
  <text x="400" y="130" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">~ 6 bytes</text>
  <text x="400" y="160" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Schema in .proto file</text>
  <text x="400" y="185" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Tooling required</text>
  <text x="400" y="210" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">~10x faster on the wire</text>
</svg>
<div class="caption">Same data, two encodings. Protobuf wins on size and speed. JSON wins on debuggability.</div>
</div>

<h2>GraphQL: let the client ask for what it wants</h2>
<p>GraphQL came out of Facebook in 2012. The problem they had: a mobile client that needs three fields shouldn't have to download a whole user object. And it shouldn't need to make five separate REST calls to assemble one screen.</p>
<p>GraphQL exposes one endpoint (usually <code>/graphql</code>). The client sends a query describing exactly what it wants. The server returns exactly that.</p>

<h3>A GraphQL query</h3>
<pre><code>query {
  user(id: 42) {
    name
    email
    posts(limit: 5) {
      title
      createdAt
    }
  }
}</code></pre>
<p>One round trip. The client got the user, and the user's recent posts, in one call, with only the fields it needs.</p>

<h3>Where GraphQL shines</h3>
<ul>
<li>Mobile and web apps with screens that need data from many sources.</li>
<li>Cases where different clients (web, iOS, Android) need different data shapes.</li>
<li>When the underlying microservices are already clean but you want one client-facing entry point.</li>
</ul>

<h3>Where GraphQL struggles</h3>
<ul>
<li>Caching. HTTP caches do not see GraphQL queries (they are all POST to one URL). You need application-level caching.</li>
<li>Authorization gets complex. Every nested field is its own auth check.</li>
<li>Performance issues like the N+1 query problem are easier to hide.</li>
<li>Server complexity. Resolver wiring, dataloaders, schema management.</li>
</ul>

<h2>How to choose</h2>
<table>
<tr><th>Use case</th><th>Best fit</th></tr>
<tr><td>Public API for many clients</td><td>REST</td></tr>
<tr><td>Internal service-to-service</td><td>gRPC</td></tr>
<tr><td>Mobile app with rich screens</td><td>GraphQL</td></tr>
<tr><td>Real-time bidirectional streams</td><td>gRPC streaming or WebSockets</td></tr>
<tr><td>Simple CRUD over HTTP</td><td>REST</td></tr>
</table>

<div class="callout tip">
<strong>You can mix</strong>
Many companies expose REST publicly for compatibility, run gRPC internally for performance, and use GraphQL as a thin facade for the mobile team. The protocol you talk depends on who you are talking to.
</div>

<p>None of these is the "future of APIs". Each has a job. Pick by use case, not by what's trending. A team I worked with rewrote a REST API as GraphQL because GraphQL was hot, then quietly switched back six months later when caching became a nightmare. The lesson is older than the protocols: pick by need.</p>
"""
}

TOPICS["websockets-realtime"] = {
    "summary": "When the server needs to push data to the client in real time, plain HTTP gets ugly. WebSockets, Server-Sent Events, and long polling are the three main tools. Each fits different cases.",
    "keywords": "WebSockets SSE long polling real-time push",
    "body": """
<h2>The push problem</h2>
<p>HTTP is request-response. The client asks, the server answers. But what if the server has new information for the client and the client doesn't know to ask? Notifications, chat messages, live scores, stock tickers, collaborative editing. The server needs to push.</p>
<p>There are three ways to fake or do real push. From oldest hack to newest standard: long polling, Server-Sent Events, and WebSockets.</p>

<h2>Long polling</h2>
<p>The client sends a request. The server holds it open, not responding, until either it has new data or a timeout (say 30s) is reached. The client immediately reconnects. The illusion is that data arrives "instantly". The reality is a steady stream of slow HTTP requests.</p>
<p><strong>Pro:</strong> works with any HTTP infrastructure. Proxies and firewalls do not care.</p>
<p><strong>Con:</strong> burns server connections. Adds latency on each cycle. Wasteful at scale.</p>
<p>Used as a fallback when WebSockets are blocked.</p>

<h2>Server-Sent Events (SSE)</h2>
<p>SSE is one-way: the server streams a sequence of text events to the client over a single long-lived HTTP connection. The client uses the browser's native <code>EventSource</code> API.</p>
<p><strong>Pro:</strong> simple. Works over plain HTTP. Auto-reconnects. Built into browsers.</p>
<p><strong>Con:</strong> server-to-client only. To send something back, the client makes a separate HTTP request.</p>
<p>Great for: live news feeds, stock prices, server-pushed notifications, real-time dashboards.</p>

<h2>WebSockets</h2>
<p>WebSockets give you a full-duplex, persistent TCP connection between client and server. Either side can send a message at any time. The connection upgrade starts as HTTP and switches to the WebSocket protocol.</p>
<p><strong>Pro:</strong> lowest latency. Full duplex. Binary or text frames. Standardized.</p>
<p><strong>Con:</strong> stateful. Each connection is a long-lived socket on the server. Load balancing is trickier (sticky sessions or specialized infrastructure). Some corporate proxies block them.</p>
<p>Great for: chat, multiplayer games, collaborative editing (Google Docs style), live trading.</p>

<div class="diagram">
<svg viewBox="0 0 700 320" xmlns="http://www.w3.org/2000/svg">
  <text x="60" y="30" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12" font-weight="600">Long Polling</text>
  <line x1="100" y1="50" x2="100" y2="100" stroke="#7c5cff" stroke-width="2"/>
  <line x1="600" y1="50" x2="600" y2="100" stroke="#7c5cff" stroke-width="2"/>
  <line x1="100" y1="55" x2="600" y2="55" stroke="#7c5cff" stroke-width="1" stroke-dasharray="3 3"/>
  <text x="350" y="70" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">request held open, then closed, then reopened (loop)</text>
  <line x1="600" y1="90" x2="100" y2="90" stroke="#7c5cff" stroke-width="1.5"/>

  <text x="60" y="135" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12" font-weight="600">SSE (one-way push)</text>
  <line x1="100" y1="155" x2="100" y2="200" stroke="#22d3ee" stroke-width="2"/>
  <line x1="600" y1="155" x2="600" y2="200" stroke="#22d3ee" stroke-width="2"/>
  <line x1="600" y1="165" x2="100" y2="165" stroke="#22d3ee" stroke-width="1.5"/>
  <line x1="600" y1="180" x2="100" y2="180" stroke="#22d3ee" stroke-width="1.5"/>
  <line x1="600" y1="195" x2="100" y2="195" stroke="#22d3ee" stroke-width="1.5"/>
  <text x="350" y="155" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">server streams events on one connection</text>

  <text x="60" y="235" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12" font-weight="600">WebSocket (bidirectional)</text>
  <line x1="100" y1="255" x2="100" y2="300" stroke="#34d399" stroke-width="2"/>
  <line x1="600" y1="255" x2="600" y2="300" stroke="#34d399" stroke-width="2"/>
  <line x1="100" y1="265" x2="600" y2="265" stroke="#34d399" stroke-width="1.5"/>
  <line x1="600" y1="280" x2="100" y2="280" stroke="#34d399" stroke-width="1.5"/>
  <line x1="100" y1="295" x2="600" y2="295" stroke="#34d399" stroke-width="1.5"/>
  <text x="350" y="255" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">both sides can send anytime, single TCP connection</text>
</svg>
<div class="caption">Three ways to keep the server-to-client channel open. WebSockets are the most flexible and most expensive.</div>
</div>

<div class="simulation">
  <div class="sim-title">Try it: polling vs WebSocket race</div>
  <div class="sim-desc">Both clients want chat messages. Polling client checks every 3 seconds. WebSocket client gets pushed instantly. Send messages and see who hears it first.</div>
  <div class="sim-canvas">
    <div style="display:flex;gap:10px;flex-wrap:wrap">
      <div style="flex:1;min-width:240px;background:#0e1117;border:1px solid #fbbf24;border-radius:8px;padding:10px">
        <div style="color:#fbbf24;font-weight:700">Polling client (every 3s)</div>
        <div id="ws-poll" style="font-family:JetBrains Mono,monospace;font-size:12px;color:#9aa3b2;margin-top:8px;min-height:60px"></div>
        <div style="margin-top:6px"><span class="sim-stat warn"><span class="lbl">Avg delay</span><span class="val" id="ws-poll-d">-</span></span></div>
      </div>
      <div style="flex:1;min-width:240px;background:#0e1117;border:1px solid #34d399;border-radius:8px;padding:10px">
        <div style="color:#34d399;font-weight:700">WebSocket client (push)</div>
        <div id="ws-ws" style="font-family:JetBrains Mono,monospace;font-size:12px;color:#9aa3b2;margin-top:8px;min-height:60px"></div>
        <div style="margin-top:6px"><span class="sim-stat good"><span class="lbl">Avg delay</span><span class="val" id="ws-ws-d">-</span></span></div>
      </div>
    </div>
  </div>
  <div class="sim-controls">
    <button class="sim-btn primary" onclick="wsSend()">Server sends a message</button>
    <button class="sim-btn" onclick="wsReset()">Reset</button>
  </div>
</div>
<script>
(function(){
  let polls = [], wss = [];
  let pollTimer = null, lastPoll = Date.now();
  function startPoll(){
    if(pollTimer) clearInterval(pollTimer);
    lastPoll = Date.now();
    pollTimer = setInterval(()=>{ lastPoll = Date.now(); }, 3000);
  }
  startPoll();
  function render(){
    const pe = document.getElementById('ws-poll'), we = document.getElementById('ws-ws');
    pe.innerHTML = polls.slice(-5).map(m=>'msg #'+m.id+' delivered after '+m.delay+'ms').join('<br>');
    we.innerHTML = wss.slice(-5).map(m=>'msg #'+m.id+' delivered after '+m.delay+'ms').join('<br>');
    const avgP = polls.length ? Math.round(polls.reduce((a,b)=>a+b.delay,0)/polls.length) : 0;
    const avgW = wss.length ? Math.round(wss.reduce((a,b)=>a+b.delay,0)/wss.length) : 0;
    document.getElementById('ws-poll-d').textContent = polls.length ? avgP+'ms' : '-';
    document.getElementById('ws-ws-d').textContent = wss.length ? avgW+'ms' : '-';
  }
  let id = 0;
  window.wsSend = ()=>{
    id++;
    const sendT = Date.now();
    // websocket: nearly instant (60ms simulated network)
    const wsDelay = 60 + Math.random()*30;
    setTimeout(()=>{ wss.push({id, delay: Math.round(wsDelay)}); render(); }, wsDelay);
    // polling: wait until next 3s tick
    const elapsed = sendT - lastPoll;
    const remaining = Math.max(0, 3000 - elapsed) + 60 + Math.random()*30;
    setTimeout(()=>{ polls.push({id, delay: Math.round(remaining)}); render(); }, remaining);
  };
  window.wsReset = ()=>{ polls=[]; wss=[]; id=0; startPoll(); render(); };
  render();
})();
</script>

<h2>Operational realities of long-lived connections</h2>
<p>Real-time systems break differently than request-response systems. Things to plan for:</p>
<ul>
<li><strong>Connection limits.</strong> Each WebSocket holds a TCP socket and memory. A single server with default tuning runs out at 50-100K connections. You need OS tuning and horizontal scaling.</li>
<li><strong>Load balancing.</strong> Round-robin breaks when each connection is stateful. Use sticky sessions, or a layer 4 load balancer that hashes by client.</li>
<li><strong>Reconnection logic.</strong> Networks drop. Phones go to sleep. Clients must reconnect with backoff and resume from where they left off.</li>
<li><strong>Backpressure.</strong> If the server pushes faster than the client can consume, queues grow forever. Implement flow control.</li>
<li><strong>Authentication.</strong> Tokens used at connect time can expire mid-connection. Plan for refresh.</li>
</ul>

<div class="callout warn">
<strong>Pick the simplest option that solves the problem</strong>
For most "real-time" needs, SSE or even long polling is enough. Use WebSockets when you actually need bidirectional, low-latency, high-frequency messaging. They are not free. Each persistent connection is a long-running headache somewhere in your infrastructure.
</div>

<h2>What about MQTT and similar?</h2>
<p>For IoT and mobile, MQTT (over TCP or WebSockets) is purpose-built: tiny payloads, QoS levels, last-will messages. AMQP and STOMP cover similar territory. WebSockets is a transport; MQTT is a higher-level protocol you can run on top.</p>

<p>Most engineers go their whole career without designing a real-time system. The day you have to, knowing the trade-offs ahead of time saves you from picking WebSockets for something a five-second poll could have done. Match the tool to the workload.</p>
"""
}
