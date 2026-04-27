"""Reliability and Performance topics."""

TOPICS = {}

TOPICS["high-availability"] = {
    "summary": "High availability is about staying up when things break. We measure it in nines, design for it with redundancy and failover, and accept that perfect uptime is a myth.",
    "keywords": "high availability HA uptime nines failover redundancy active passive active active SLA",
    "body": """
<h2>What does high availability actually mean</h2>
<p>When someone says a system is highly available, they mean it stays up almost all the time, even when individual pieces fail. The fancy way to describe this is in nines. Two nines means 99 percent uptime, which sounds great until you do the math and realize it allows for about three and a half days of downtime a year. Three nines is around 8 hours and 45 minutes per year. Four nines is roughly 52 minutes. Five nines, the gold standard most people throw around without understanding the cost, allows only 5 minutes and 15 seconds of downtime in a year. That includes planned maintenance, deploys, network blips, and that 3am page nobody wants.</p>

<p>The point I want you to take away is this: every additional nine costs roughly ten times more to engineer. Going from 99 to 99.9 is a different game than going from 99.9 to 99.99. Most internal tools live happily at three nines. Payment systems, healthcare, anything where downtime means money or lives, push toward four or five.</p>

<div class="diagram">
<svg viewBox="0 0 760 360" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="ha-bar" x1="0" x2="1" y1="0" y2="0">
      <stop offset="0" stop-color="#7c5cff"/>
      <stop offset="1" stop-color="#22d3ee"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="760" height="360" fill="transparent"/>
  <text x="380" y="32" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">Availability in Nines, Visualized</text>
  <text x="380" y="54" text-anchor="middle" fill="#9aa3b2" font-size="13">Allowed downtime per year</text>

  <g font-family="Inter,sans-serif">
    <text x="80" y="100" fill="#e6e8ee" font-size="14" font-weight="600">99%</text>
    <rect x="140" y="86" width="540" height="22" rx="6" fill="url(#ha-bar)"/>
    <text x="690" y="102" fill="#9aa3b2" font-size="13">3.65 days</text>

    <text x="80" y="150" fill="#e6e8ee" font-size="14" font-weight="600">99.9%</text>
    <rect x="140" y="136" width="180" height="22" rx="6" fill="url(#ha-bar)"/>
    <text x="330" y="152" fill="#9aa3b2" font-size="13">8h 45m</text>

    <text x="80" y="200" fill="#e6e8ee" font-size="14" font-weight="600">99.99%</text>
    <rect x="140" y="186" width="60" height="22" rx="6" fill="url(#ha-bar)"/>
    <text x="210" y="202" fill="#9aa3b2" font-size="13">52 min</text>

    <text x="80" y="250" fill="#e6e8ee" font-size="14" font-weight="600">99.999%</text>
    <rect x="140" y="236" width="14" height="22" rx="6" fill="url(#ha-bar)"/>
    <text x="164" y="252" fill="#9aa3b2" font-size="13">5 min</text>
  </g>
  <text x="380" y="320" text-anchor="middle" fill="#6b7280" font-size="12">Each extra nine roughly 10x the engineering effort and infrastructure cost</text>
</svg>
</div>

<h2>The patterns that get you there</h2>

<h3>Redundancy</h3>
<p>You can not be highly available with one server. If that server dies, you are down. Redundancy means running multiple copies of every component that matters. Two web servers behind a load balancer. Two database replicas. Two availability zones. The math is simple: if one server has 99 percent uptime, two independent ones together have 99.99 percent (assuming failures are uncorrelated, which they often are not, but the principle holds).</p>

<h3>Failover</h3>
<p>Redundancy is useless if traffic does not actually shift when something fails. Failover is the mechanism. In active-passive, one node serves traffic and the other sits warm waiting to take over. In active-active, both serve traffic and you just stop sending to the broken one. Active-active is more efficient but harder to build because both nodes need to handle writes safely.</p>

<h3>Health checks and circuit breakers</h3>
<p>Failover only triggers if you can detect failure quickly. Load balancers ping each server every few seconds. If three checks fail in a row, that server is removed from the pool. Inside services, circuit breakers stop sending traffic to a downstream that is clearly broken, which prevents your healthy server from melting down trying to reach a dead one.</p>

<h3>Graceful degradation</h3>
<p>The best HA systems do not just stay up, they fall back gracefully. If the recommendation service is down, show a generic list. If the comments database is slow, hide comments but render the post. The user gets a slightly worse experience instead of a 500 page.</p>

<div class="callout">
<strong>Note:</strong> Most outages are not because the cloud went down. They are because someone deployed broken code at 4pm on a Friday, or a config change took down the load balancer. Redundancy does not save you from yourself. Canary deploys, feature flags, and rollback plans do.
</div>

<h2>Failure domains</h2>
<p>When you design for HA, think about what is shared. Two servers in the same rack share a power cable. Two racks in the same datacenter share a generator. Two datacenters in the same region share a fiber path. The smaller your failure domain, the better your isolation. Cloud providers split this for you with zones and regions. A multi-zone deployment survives a single zone outage. A multi-region deployment survives an entire region going dark, but it costs more and adds latency to writes.</p>

<h2>SLAs, SLOs, SLIs</h2>
<p>SLA is what you promise customers contractually, with money attached if you miss. SLO is your internal goal, usually slightly stricter than the SLA so you have a buffer. SLI is the actual measurement of what is happening right now. The error budget is the gap between your SLO and 100 percent. If your SLO is 99.9, you have 0.1 percent of error budget per month. Once you burn through it, you stop shipping risky features and focus on stability. This is the core idea behind site reliability engineering as Google practices it.</p>
""",
}

TOPICS["rate-limiting"] = {
    "summary": "Rate limiting is how you protect a system from being overwhelmed, whether by a buggy client, a malicious actor, or just genuine traffic spikes. We will look at the four classic algorithms and where each fits.",
    "keywords": "rate limiting throttling token bucket leaky bucket fixed window sliding window 429 quota",
    "body": """
<h2>Why rate limit at all</h2>
<p>Picture this: your API serves 1000 requests per second comfortably. Some intern writes a script with a typo and accidentally fires 50 thousand requests per second from one IP. Without rate limiting, your servers crash, your database gets hammered, and every legitimate user gets a 500 error. Rate limiting puts a ceiling on how fast any single client (or the system overall) can hit you. It protects you from abuse, from buggy clients, from cost runaways on metered services, and from cascading failures.</p>

<p>The HTTP status code for rate limiting is 429 Too Many Requests. Good rate limiters also send a <code>Retry-After</code> header so the client knows when to try again instead of hammering you in a loop.</p>

<h2>The four algorithms</h2>

<h3>Fixed window</h3>
<p>Simplest. Count requests in a calendar window, like "100 requests per minute starting at the top of the minute". Easy to implement with a counter and a timer. The problem is the boundary effect: a client can fire 100 requests at 12:00:59 and 100 more at 12:01:00, getting 200 requests in two seconds and still passing the check.</p>

<h3>Sliding window log</h3>
<p>Keep a timestamp for every request in the last 60 seconds. To check, count entries newer than (now minus 60s). Accurate but expensive — you store one entry per request.</p>

<h3>Sliding window counter</h3>
<p>A clever compromise. Keep two fixed-window counters and weight them by how far through the current window you are. If you are 30 percent into the current minute, the rate is roughly (70 percent of last minute) plus (current minute count). Cheap and very close to accurate.</p>

<h3>Token bucket</h3>
<p>Imagine a bucket that fills with tokens at a steady rate, say 10 tokens per second, capped at 100. Every request consumes one token. If the bucket is empty, you reject. This naturally allows short bursts (use up the saved tokens) while enforcing the long-run average. Most production systems use this.</p>

<h3>Leaky bucket</h3>
<p>Cousin of token bucket. Requests enter a queue that drains at a fixed rate. If the queue is full, new requests are dropped. Smooths traffic into a constant outflow. Used a lot in network gear.</p>

<div class="diagram">
<svg viewBox="0 0 760 360" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="760" height="360" fill="transparent"/>
  <text x="380" y="30" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">Token Bucket Algorithm</text>

  <!-- Refill source -->
  <text x="100" y="90" fill="#9aa3b2" font-size="12">Refill: 10 tokens/sec</text>
  <path d="M 100 100 L 200 100" stroke="#22d3ee" stroke-width="2" stroke-dasharray="4,4"/>
  <polygon points="200,100 192,96 192,104" fill="#22d3ee"/>

  <!-- Bucket -->
  <rect x="220" y="80" width="160" height="200" rx="8" fill="rgba(124,92,255,0.1)" stroke="#7c5cff" stroke-width="2"/>
  <text x="300" y="70" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Bucket (cap: 100)</text>

  <!-- Tokens (circles) -->
  <g fill="#22d3ee">
    <circle cx="240" cy="270" r="6"/>
    <circle cx="260" cy="270" r="6"/>
    <circle cx="280" cy="270" r="6"/>
    <circle cx="300" cy="270" r="6"/>
    <circle cx="320" cy="270" r="6"/>
    <circle cx="340" cy="270" r="6"/>
    <circle cx="360" cy="270" r="6"/>
    <circle cx="245" cy="250" r="6"/>
    <circle cx="270" cy="250" r="6"/>
    <circle cx="295" cy="250" r="6"/>
    <circle cx="320" cy="250" r="6"/>
    <circle cx="345" cy="250" r="6"/>
  </g>

  <!-- Request side -->
  <path d="M 380 180 L 480 180" stroke="#e6e8ee" stroke-width="2"/>
  <polygon points="480,180 472,176 472,184" fill="#e6e8ee"/>
  <text x="430" y="170" text-anchor="middle" fill="#9aa3b2" font-size="12">consume 1 token</text>

  <rect x="490" y="140" width="180" height="80" rx="8" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
  <text x="580" y="170" text-anchor="middle" fill="#22c55e" font-size="14" font-weight="600">Request</text>
  <text x="580" y="195" text-anchor="middle" fill="#22c55e" font-size="13">Allowed (200 OK)</text>

  <!-- No tokens path -->
  <path d="M 380 250 Q 430 280 490 280" stroke="#ef4444" stroke-width="2" stroke-dasharray="4,4" fill="none"/>
  <text x="430" y="270" text-anchor="middle" fill="#ef4444" font-size="12">if empty</text>

  <rect x="490" y="260" width="180" height="60" rx="8" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
  <text x="580" y="285" text-anchor="middle" fill="#ef4444" font-size="14" font-weight="600">429 Too Many</text>
  <text x="580" y="305" text-anchor="middle" fill="#ef4444" font-size="13">Retry-After: 5</text>
</svg>
</div>

<div class="simulation">
  <div class="sim-title">Try it: token bucket in motion</div>
  <div class="sim-desc">Tokens refill at the configured rate. Send single requests or a burst. Watch the bucket empty and refill. Allowed requests turn green, rejected turn red.</div>
  <div class="sim-canvas" id="rl-canvas">
    <svg viewBox="0 0 700 220" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:700px;display:block;margin:auto" id="rl-svg"></svg>
  </div>
  <div class="sim-controls">
    <span class="sim-slider">Capacity: <span id="rl-cap-val">10</span><input type="range" min="3" max="20" value="10" id="rl-cap" oninput="rlSetCap(this.value)"></span>
    <span class="sim-slider">Refill /sec: <span id="rl-refill-val">2</span><input type="range" min="1" max="10" value="2" id="rl-refill" oninput="rlSetRefill(this.value)"></span>
    <button class="sim-btn primary" onclick="rlRequest()">Send 1 request</button>
    <button class="sim-btn" onclick="rlBurst(15)">Burst of 15</button>
    <span class="sim-stat good"><span class="lbl">Allowed</span><span class="val" id="rl-ok">0</span></span>
    <span class="sim-stat bad"><span class="lbl">429s</span><span class="val" id="rl-no">0</span></span>
    <button class="sim-btn" onclick="rlReset()">Reset</button>
  </div>
</div>
<script>
(function(){
  const state = { cap: 10, refill: 2, tokens: 10, ok: 0, no: 0, lastTick: Date.now() };
  function tick(){
    const now = Date.now();
    const dt = (now - state.lastTick) / 1000;
    state.tokens = Math.min(state.cap, state.tokens + dt * state.refill);
    state.lastTick = now;
    render();
  }
  function render(){
    const svg = document.getElementById('rl-svg');
    const pct = state.tokens / state.cap;
    let html = '';
    html += '<rect x="40" y="30" width="120" height="160" rx="10" fill="rgba(124,92,255,0.08)" stroke="#7c5cff" stroke-width="2"/>';
    const fillH = 156 * pct;
    const color = pct > 0.5 ? '#34d399' : pct > 0.2 ? '#fbbf24' : '#f87171';
    html += '<rect x="42" y="'+(188-fillH)+'" width="116" height="'+fillH+'" rx="9" fill="'+color+'" opacity="0.5"/>';
    html += '<text x="100" y="20" text-anchor="middle" fill="#9aa3b2" font-size="11">Bucket (cap '+state.cap+')</text>';
    html += '<text x="100" y="115" text-anchor="middle" fill="#fff" font-size="22" font-weight="700">'+state.tokens.toFixed(1)+'</text>';
    html += '<text x="100" y="135" text-anchor="middle" fill="#9aa3b2" font-size="11">tokens</text>';
    html += '<path d="M 200 110 L 280 110" stroke="#22d3ee" stroke-width="2" stroke-dasharray="4 4"/>';
    html += '<polygon points="280,110 272,106 272,114" fill="#22d3ee"/>';
    html += '<text x="240" y="100" text-anchor="middle" fill="#22d3ee" font-size="11">+'+state.refill+'/s</text>';
    html += '<rect x="300" y="80" width="160" height="60" rx="8" fill="rgba(34,211,238,0.08)" stroke="#22d3ee"/>';
    html += '<text x="380" y="105" text-anchor="middle" fill="#22d3ee" font-size="13" font-weight="700">Refill source</text>';
    html += '<text x="380" y="125" text-anchor="middle" fill="#9aa3b2" font-size="11">tokens added every tick</text>';
    html += '<g id="rl-reqs">';
    state.events.forEach((e,i)=>{
      const x = 540 + (i % 8) * 18, y = 50 + Math.floor(i/8) * 22;
      html += '<circle cx="'+x+'" cy="'+y+'" r="7" fill="'+(e.ok?'#34d399':'#f87171')+'"/>';
    });
    html += '</g>';
    svg.innerHTML = html;
    document.getElementById('rl-ok').textContent = state.ok;
    document.getElementById('rl-no').textContent = state.no;
  }
  state.events = [];
  window.rlRequest = ()=>{
    tick();
    if(state.tokens >= 1){ state.tokens--; state.ok++; state.events.push({ok:true}); }
    else { state.no++; state.events.push({ok:false}); }
    if(state.events.length > 32) state.events = state.events.slice(-32);
    render();
  };
  window.rlBurst = (n)=>{ for(let i=0;i<n;i++) setTimeout(rlRequest, i*40); };
  window.rlSetCap = (v)=>{ state.cap = parseInt(v); state.tokens = Math.min(state.tokens, state.cap); document.getElementById('rl-cap-val').textContent = v; render(); };
  window.rlSetRefill = (v)=>{ state.refill = parseInt(v); document.getElementById('rl-refill-val').textContent = v; render(); };
  window.rlReset = ()=>{ state.tokens = state.cap; state.ok=0; state.no=0; state.events=[]; render(); };
  setInterval(()=>{ tick(); }, 200);
  render();
})();
</script>

<h2>Where to put the rate limiter</h2>
<p>The closer to the edge, the cheaper bad traffic is to drop. Most companies layer it: at the CDN or WAF (cheap volumetric protection), at the API gateway (per-user, per-API-key limits), and inside services (per-tenant limits, expensive operation limits). The deeper you go, the more you have already paid for the request.</p>

<h2>Distributed rate limiting</h2>
<p>One server with a counter is easy. Twenty servers behind a load balancer is harder. You can not have each server count independently because a client could route around the limit by hitting different servers. The standard answer is a shared store like Redis. Each request runs an atomic INCR with a TTL on a key like <code>rate:user-42:minute-1234</code>. Redis handles a lot of these per second, and many providers ship managed solutions.</p>

<div class="callout">
<strong>Production tip:</strong> Always include rate limit info in response headers so clients can self-throttle: <code>X-RateLimit-Limit</code>, <code>X-RateLimit-Remaining</code>, <code>X-RateLimit-Reset</code>. Polite clients will respect them. Hostile ones will not, but at least your good clients can be good.
</div>
""",
}

TOPICS["idempotency"] = {
    "summary": "An idempotent operation produces the same result no matter how many times you call it. In distributed systems where retries are inevitable, this property is the difference between a robust API and one that double charges every customer.",
    "keywords": "idempotency idempotent retries duplicate exactly once at least once payments",
    "body": """
<h2>The problem in one sentence</h2>
<p>Networks lose packets. Clients time out and retry. Without idempotency, retries duplicate work. The customer gets charged twice. The email goes out twice. The order is shipped twice. Idempotency is how you make a retry safe.</p>

<p>Formally, an operation is idempotent if calling it once and calling it ten times have the same effect. Setting a value is idempotent. Incrementing a counter is not. Deleting a record is idempotent (it is gone, deleting it again is a no-op). Creating a record is usually not, because two creates make two records.</p>

<h2>How HTTP methods line up</h2>
<table>
<thead><tr><th>Method</th><th>Idempotent?</th><th>Why</th></tr></thead>
<tbody>
<tr><td>GET</td><td>Yes</td><td>Reads do not change state.</td></tr>
<tr><td>PUT</td><td>Yes</td><td>Replaces resource. Doing it twice gives the same final state.</td></tr>
<tr><td>DELETE</td><td>Yes</td><td>Once it is gone, deleting again is a no-op.</td></tr>
<tr><td>POST</td><td>No (by default)</td><td>Creates a new resource each time.</td></tr>
<tr><td>PATCH</td><td>Depends</td><td>"Set field to X" yes. "Increment field" no.</td></tr>
</tbody>
</table>

<h2>The idempotency key pattern</h2>
<p>For operations that are not naturally idempotent (POST, payments, order placement), the common pattern is the idempotency key. The client generates a unique ID, usually a UUID, and sends it in a header like <code>Idempotency-Key</code>. The server stores the result against that key. If the same key shows up again within some window (typically 24 hours), the server returns the stored result instead of repeating the operation.</p>

<div class="diagram">
<svg viewBox="0 0 760 380" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="760" height="380" fill="transparent"/>
  <text x="380" y="30" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">Idempotency Key Flow</text>

  <!-- Client -->
  <rect x="40" y="80" width="120" height="60" rx="8" fill="rgba(124,92,255,0.1)" stroke="#7c5cff" stroke-width="2"/>
  <text x="100" y="115" text-anchor="middle" fill="#e6e8ee" font-size="14" font-weight="600">Client</text>

  <!-- Server -->
  <rect x="320" y="80" width="120" height="60" rx="8" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="2"/>
  <text x="380" y="115" text-anchor="middle" fill="#e6e8ee" font-size="14" font-weight="600">Server</text>

  <!-- Store -->
  <rect x="600" y="80" width="120" height="60" rx="8" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
  <text x="660" y="105" text-anchor="middle" fill="#e6e8ee" font-size="14" font-weight="600">Idempotency</text>
  <text x="660" y="125" text-anchor="middle" fill="#e6e8ee" font-size="14" font-weight="600">Store (Redis)</text>

  <!-- First request -->
  <text x="100" y="180" fill="#22c55e" font-size="13" font-weight="600">1st request</text>
  <path d="M 160 200 L 320 200" stroke="#22c55e" stroke-width="2"/>
  <polygon points="320,200 312,196 312,204" fill="#22c55e"/>
  <text x="240" y="195" text-anchor="middle" fill="#9aa3b2" font-size="12">POST /charge, key=abc-123</text>

  <path d="M 440 200 L 600 200" stroke="#22c55e" stroke-width="2"/>
  <polygon points="600,200 592,196 592,204" fill="#22c55e"/>
  <text x="520" y="195" text-anchor="middle" fill="#9aa3b2" font-size="12">SET key=abc-123</text>

  <!-- Side effect -->
  <text x="380" y="230" text-anchor="middle" fill="#fbbf24" font-size="12">→ charge customer once</text>

  <!-- Network failure -->
  <text x="100" y="280" fill="#ef4444" font-size="13" font-weight="600">Retry (network blip)</text>
  <path d="M 160 300 L 320 300" stroke="#ef4444" stroke-width="2" stroke-dasharray="4,4"/>
  <polygon points="320,300 312,296 312,304" fill="#ef4444"/>
  <text x="240" y="295" text-anchor="middle" fill="#9aa3b2" font-size="12">POST /charge, key=abc-123</text>

  <path d="M 440 300 L 600 300" stroke="#22d3ee" stroke-width="2"/>
  <polygon points="440,300 448,296 448,304" fill="#22d3ee"/>
  <text x="520" y="295" text-anchor="middle" fill="#9aa3b2" font-size="12">key found → return cached</text>
  <text x="380" y="335" text-anchor="middle" fill="#22c55e" font-size="12">✓ no double charge</text>
</svg>
</div>

<h2>How to actually implement it</h2>
<p>The naive version is: check if key exists, if yes return stored response, if no do the work and store the response. The race condition is obvious — two requests with the same key arrive at the same time, both check, both miss, both do the work. The fix is an atomic insert with a unique constraint on the key column. Whichever insert wins does the work, the other gets a duplicate-key error and waits, then reads the stored response.</p>

<p>Stripe published their approach which is the de facto standard. They store the request fingerprint, the response, and the status. If a key is reused with a different request body, they reject it as a conflict. The window is 24 hours, which covers any reasonable retry scenario but lets keys eventually expire.</p>

<h2>Idempotency at the database layer</h2>
<p>Sometimes you can lean on the database. <code>INSERT ... ON CONFLICT DO NOTHING</code> in Postgres is idempotent. <code>PUT</code> in DynamoDB is idempotent. Using the natural primary key (like an order ID generated by the client) as the database key gives you idempotency for free.</p>

<div class="callout">
<strong>Rule of thumb:</strong> If a request can have side effects (charging money, sending notifications, decrementing inventory), it must be idempotent. Otherwise the first network blip is going to ruin somebody's day.
</div>
""",
}

TOPICS["retries-backoff"] = {
    "summary": "Retries are how distributed systems heal from transient failures. Exponential backoff with jitter is how you retry without making the failure worse. This is one of those small ideas with huge impact.",
    "keywords": "retries exponential backoff jitter thundering herd transient failure timeout",
    "body": """
<h2>Why retries matter</h2>
<p>In a distributed system, most failures are transient. A network blip, a brief CPU spike, a momentary GC pause, a load balancer reshuffle. If your code gives up on the first error, you turn a 50 millisecond hiccup into a permanent failure for the user. A retry, in most cases, just works the second time.</p>

<p>But retries are also dangerous. If your downstream is overloaded and every client retries immediately, you have just multiplied the load by however many retries you allow. You took a system that was struggling and made it die. This is called a retry storm or thundering herd.</p>

<h2>Naive retry is wrong</h2>
<pre><code>for attempt in range(3):
    try:
        return call_api()
    except TransientError:
        continue  # immediate retry, no delay</code></pre>
<p>Three problems with this. First, no delay means you hit the downstream three times in milliseconds, which is exactly when it least wants more traffic. Second, no jitter means every client retries at the same instant, creating synchronized waves. Third, no cap means a flapping downstream burns CPU on retries forever.</p>

<h2>Exponential backoff</h2>
<p>The fix is to wait longer between each retry. Wait 1 second, then 2, then 4, then 8. The idea is that if the system is in trouble, give it room to recover. Most retries succeed in the first one or two attempts anyway, so longer waits later cost you very little in the success case but save your downstream in the failure case.</p>

<pre><code>delay = base * (2 ** attempt)
# attempt 0: 1s, attempt 1: 2s, attempt 2: 4s, attempt 3: 8s</code></pre>

<h2>Why jitter matters</h2>
<p>Pure exponential backoff still synchronizes clients. If a thousand clients all hit a 500 at the same instant, they all wait exactly 1 second, then all retry at the same instant, then all wait 2, and so on. The downstream sees thundering waves. Jitter breaks the synchrony by adding randomness.</p>

<p>The AWS recommended pattern is "full jitter": pick a random delay between zero and the exponential value.</p>
<pre><code>delay = random.uniform(0, base * (2 ** attempt))</code></pre>
<p>This spreads retries evenly across the backoff window, smoothing the load on the downstream.</p>

<div class="diagram">
<svg viewBox="0 0 760 360" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="760" height="360" fill="transparent"/>
  <text x="380" y="30" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">Retry Patterns: Load Over Time</text>

  <!-- Without jitter -->
  <text x="100" y="80" fill="#ef4444" font-size="13" font-weight="600">Without jitter (synchronized waves)</text>
  <line x1="80" y1="160" x2="380" y2="160" stroke="#3a3f4b" stroke-width="1"/>
  <g fill="#ef4444">
    <rect x="100" y="120" width="20" height="40"/>
    <rect x="160" y="100" width="20" height="60"/>
    <rect x="240" y="90" width="20" height="70"/>
    <rect x="340" y="120" width="20" height="40"/>
  </g>
  <text x="100" y="180" fill="#6b7280" font-size="11">t=0</text>
  <text x="160" y="180" fill="#6b7280" font-size="11">+1s</text>
  <text x="240" y="180" fill="#6b7280" font-size="11">+3s</text>
  <text x="340" y="180" fill="#6b7280" font-size="11">+7s</text>

  <!-- With jitter -->
  <text x="500" y="80" fill="#22c55e" font-size="13" font-weight="600">With full jitter (smoothed)</text>
  <line x1="420" y1="160" x2="720" y2="160" stroke="#3a3f4b" stroke-width="1"/>
  <g fill="#22c55e">
    <rect x="430" y="140" width="8" height="20"/>
    <rect x="450" y="135" width="8" height="25"/>
    <rect x="470" y="138" width="8" height="22"/>
    <rect x="490" y="142" width="8" height="18"/>
    <rect x="510" y="138" width="8" height="22"/>
    <rect x="530" y="140" width="8" height="20"/>
    <rect x="555" y="138" width="8" height="22"/>
    <rect x="580" y="140" width="8" height="20"/>
    <rect x="610" y="142" width="8" height="18"/>
    <rect x="640" y="140" width="8" height="20"/>
    <rect x="675" y="138" width="8" height="22"/>
    <rect x="700" y="142" width="8" height="18"/>
  </g>
  <text x="430" y="180" fill="#6b7280" font-size="11">t=0</text>
  <text x="700" y="180" fill="#6b7280" font-size="11">+8s</text>

  <!-- Bottom: code samples -->
  <text x="100" y="240" fill="#9aa3b2" font-size="12" font-family="JetBrains Mono">delay = base * 2^attempt</text>
  <text x="500" y="240" fill="#9aa3b2" font-size="12" font-family="JetBrains Mono">delay = random(0, base * 2^attempt)</text>

  <text x="380" y="310" text-anchor="middle" fill="#9aa3b2" font-size="13">Same number of retries, but the downstream sees steady load instead of waves</text>
</svg>
</div>

<div class="simulation">
  <div class="sim-title">Try it: thundering herd vs jittered backoff</div>
  <div class="sim-desc">100 clients all see a failure at t=0. Toggle jitter and click Retry. Watch the synchronized waves disappear.</div>
  <div class="sim-canvas" id="rb-canvas">
    <svg viewBox="0 0 700 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:700px;display:block;margin:auto" id="rb-svg"></svg>
  </div>
  <div class="sim-controls">
    <span class="sim-toggle"><label><input type="checkbox" id="rb-jitter" checked onchange="rbToggle(this.checked)"> Full jitter</label></span>
    <button class="sim-btn primary" onclick="rbRun()">Run retry storm</button>
    <button class="sim-btn" onclick="rbReset()">Reset</button>
    <span class="sim-stat warn"><span class="lbl">Peak load</span><span class="val" id="rb-peak">0</span></span>
  </div>
</div>
<script>
(function(){
  const state = { jitter: true, hits: new Array(80).fill(0), peak: 0 };
  function render(){
    const svg = document.getElementById('rb-svg');
    let html = '';
    html += '<line x1="40" y1="200" x2="660" y2="200" stroke="#3a3f4b" stroke-width="1"/>';
    html += '<line x1="40" y1="40" x2="40" y2="200" stroke="#3a3f4b" stroke-width="1"/>';
    html += '<text x="40" y="230" fill="#9aa3b2" font-size="11">t=0</text>';
    html += '<text x="660" y="230" text-anchor="end" fill="#9aa3b2" font-size="11">t=8s</text>';
    html += '<text x="20" y="45" fill="#9aa3b2" font-size="11" text-anchor="end">load</text>';
    const max = Math.max(state.peak, 10);
    state.hits.forEach((h,i)=>{
      if(h>0){
        const x = 40 + i * (620/80);
        const barH = (h/max) * 150;
        const color = h > max * 0.5 ? '#f87171' : h > max * 0.25 ? '#fbbf24' : '#34d399';
        html += '<rect x="'+x+'" y="'+(200-barH)+'" width="6" height="'+barH+'" fill="'+color+'"/>';
      }
    });
    html += '<text x="350" y="22" text-anchor="middle" fill="#22d3ee" font-size="13" font-weight="700">' + (state.jitter ? 'WITH jitter (smooth)' : 'WITHOUT jitter (waves)') + '</text>';
    svg.innerHTML = html;
    document.getElementById('rb-peak').textContent = state.peak;
  }
  window.rbToggle = (b)=>{ state.jitter = b; render(); };
  window.rbRun = ()=>{
    state.hits = new Array(80).fill(0); state.peak = 0;
    for(let i=0;i<100;i++){
      const base = 1.0;
      let attempt = 0, maxAttempts = 3;
      const schedule = (att)=>{
        if(att >= maxAttempts) return;
        let delay;
        if(state.jitter){
          delay = Math.random() * base * Math.pow(2, att);
        } else {
          delay = base * Math.pow(2, att);
        }
        const bucket = Math.floor(delay * 10);
        if(bucket < state.hits.length){
          state.hits[bucket]++;
          if(state.hits[bucket] > state.peak) state.peak = state.hits[bucket];
        }
        schedule(att+1);
      };
      schedule(0);
    }
    render();
  };
  window.rbReset = ()=>{ state.hits = new Array(80).fill(0); state.peak = 0; render(); };
  render();
})();
</script>

<h2>What you should NOT retry</h2>
<p>Not every error deserves a retry. Retrying makes things worse if the failure is permanent.</p>
<ul>
<li><strong>4xx errors (except 429 and 408):</strong> Bad request, unauthorized, not found. Retrying does not change anything. The exception is 429 Too Many Requests (back off and retry) and 408 Request Timeout.</li>
<li><strong>Validation errors:</strong> Your input is wrong. It will be wrong again next time.</li>
<li><strong>Non-idempotent writes without an idempotency key:</strong> Retrying might create duplicates. See the idempotency topic.</li>
</ul>
<p>What you SHOULD retry: 5xx errors, network timeouts, connection resets, 429s with a Retry-After header, and any clearly transient infrastructure failure.</p>

<h2>The retry budget</h2>
<p>Cap the total number of retries (usually 3 to 5) and cap the maximum delay (usually 30 to 60 seconds). Beyond that, fail loudly. Some teams also implement a global retry budget at the service level: if more than X percent of traffic is retries, stop retrying and let the failure propagate. This prevents the service from drowning in its own retries.</p>

<div class="callout">
<strong>Combine with circuit breakers:</strong> Retries handle individual transient failures. Circuit breakers handle sustained failures. Together they cover both ends of the spectrum without making things worse.
</div>
""",
}
