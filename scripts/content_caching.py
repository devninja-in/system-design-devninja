TOPICS = {}

TOPICS["caching-strategies"] = {
    "summary": "A cache stores recent or popular data closer to where it is used. Pick the right read and write strategy and you turn a slow database into a fast service. Pick wrong and you serve stale or lost data.",
    "keywords": "caching strategy cache aside read through write through write back",
    "body": """
<h2>Why we cache</h2>
<p>Memory access is roughly 100x faster than SSD, which is roughly 100x faster than disk. A network call to your database might take 5-10ms. A cache lookup is sub-millisecond. If you can serve a request from cache instead of the database, the request is 10x to 100x faster, and your database does 10x to 100x less work.</p>
<p>Caching is the single highest-leverage performance technique in system design. The interview answer "we'd cache that" is right surprisingly often. The follow-up question is always "how exactly?". That's what this topic covers.</p>

<h2>Where caches live</h2>
<ul>
<li><strong>Browser cache.</strong> The client itself stores responses.</li>
<li><strong>CDN cache.</strong> Covered separately. Edge-of-network.</li>
<li><strong>Reverse proxy cache.</strong> NGINX, Varnish.</li>
<li><strong>Application-level cache.</strong> Redis, Memcached. The "cache layer" you usually mean.</li>
<li><strong>In-process cache.</strong> A hash map in your app. Fastest, smallest, lost on restart.</li>
<li><strong>Database cache.</strong> The DB's own buffer pool. Mostly invisible to you.</li>
</ul>

<h2>The five read/write patterns</h2>

<h3>1. Cache-aside (lazy loading)</h3>
<p>The application checks the cache first. If miss, it reads from the database, then populates the cache. Writes go directly to the database; the cache is invalidated.</p>
<pre><code>data = cache.get(key)
if data is None:
    data = db.query(key)
    cache.set(key, data, ttl=300)
return data</code></pre>
<p>Most popular pattern. Simple. Resilient (cache failure does not break reads, just makes them slower). Risk: cache and database can drift if invalidation is missed.</p>

<h3>2. Read-through</h3>
<p>The cache layer itself reads from the database on a miss. The application talks only to the cache. Simpler app code, but the cache library has to support it (DynamoDB DAX, Hazelcast).</p>

<h3>3. Write-through</h3>
<p>Every write goes to the cache and the database synchronously. The cache is always fresh. Cost: writes are slower (two systems must succeed).</p>

<h3>4. Write-behind (write-back)</h3>
<p>Writes go to the cache. The cache asynchronously flushes to the database. Fast writes. Risk: cache crash between write and flush loses data.</p>

<h3>5. Write-around</h3>
<p>Writes go straight to the database, skipping the cache. Cache is populated only on read. Useful when written data is rarely read soon after (event logs).</p>

<div class="diagram">
<svg viewBox="0 0 700 320" xmlns="http://www.w3.org/2000/svg">
  <text x="350" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">CACHE-ASIDE FLOW</text>

  <rect x="40" y="80" width="120" height="50" rx="8" fill="#11141b" stroke="#7c5cff"/>
  <text x="100" y="110" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">App</text>

  <rect x="280" y="80" width="120" height="50" rx="8" fill="#11141b" stroke="#22d3ee"/>
  <text x="340" y="100" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="13" font-weight="700">Cache</text>
  <text x="340" y="118" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Redis</text>

  <ellipse cx="580" cy="105" rx="60" ry="22" fill="none" stroke="#7c5cff" stroke-width="1.5"/>
  <text x="580" y="110" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="13">Database</text>

  <line x1="160" y1="100" x2="280" y2="100" stroke="#22d3ee" marker-end="url(#cAr)"/>
  <text x="220" y="92" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="11">1. GET</text>

  <line x1="280" y1="115" x2="160" y2="115" stroke="#34d399" marker-end="url(#cAg)"/>
  <text x="220" y="135" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="11">2. hit → return</text>

  <line x1="160" y1="180" x2="520" y2="180" stroke="#fbbf24" marker-end="url(#cAy)"/>
  <text x="340" y="172" text-anchor="middle" fill="#fbbf24" font-family="Inter,sans-serif" font-size="11">2'. miss → query DB</text>

  <line x1="520" y1="220" x2="160" y2="220" stroke="#7c5cff" marker-end="url(#cAp)"/>
  <text x="340" y="240" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="11">3'. result → app</text>

  <line x1="100" y1="240" x2="280" y2="200" stroke="#7c5cff" stroke-dasharray="3 3" marker-end="url(#cAp)"/>
  <text x="190" y="255" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">4'. populate cache</text>

  <defs>
    <marker id="cAr" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#22d3ee"/></marker>
    <marker id="cAg" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#34d399"/></marker>
    <marker id="cAy" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#fbbf24"/></marker>
    <marker id="cAp" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#7c5cff"/></marker>
  </defs>
</svg>
<div class="caption">Cache-aside: the app handles the dance. Hit returns fast; miss triggers DB read and cache fill.</div>
</div>

<div class="simulation">
  <div class="sim-title">Try it: cache-aside vs write-through vs write-back</div>
  <div class="sim-desc">Each strategy faces a workload of reads and writes plus an unexpected cache crash. Watch which one keeps data, which one stays consistent, and which loses writes.</div>
  <div class="sim-canvas">
    <div style="display:flex;gap:10px;flex-wrap:wrap">
      <div style="flex:1;min-width:200px;background:#0e1117;border:1px solid #1a1f2b;border-radius:8px;padding:10px">
        <div style="color:#22d3ee;font-weight:700">Cache-aside</div>
        <div id="cs-aside" style="font-family:JetBrains Mono,monospace;font-size:12px;color:#9aa3b2;margin-top:6px"></div>
      </div>
      <div style="flex:1;min-width:200px;background:#0e1117;border:1px solid #1a1f2b;border-radius:8px;padding:10px">
        <div style="color:#7c5cff;font-weight:700">Write-through</div>
        <div id="cs-thru" style="font-family:JetBrains Mono,monospace;font-size:12px;color:#9aa3b2;margin-top:6px"></div>
      </div>
      <div style="flex:1;min-width:200px;background:#0e1117;border:1px solid #1a1f2b;border-radius:8px;padding:10px">
        <div style="color:#fbbf24;font-weight:700">Write-back</div>
        <div id="cs-back" style="font-family:JetBrains Mono,monospace;font-size:12px;color:#9aa3b2;margin-top:6px"></div>
      </div>
    </div>
  </div>
  <div class="sim-controls">
    <button class="sim-btn primary" onclick="csWrite()">Write user profile</button>
    <button class="sim-btn" onclick="csRead()">Read user profile</button>
    <button class="sim-btn danger" onclick="csCrash()">Crash cache</button>
    <button class="sim-btn" onclick="csReset()">Reset</button>
  </div>
</div>
<script>
(function(){
  const state = {
    aside: {cache:null, db:'v0', log:[]},
    thru: {cache:null, db:'v0', log:[]},
    back: {cache:null, db:'v0', log:[], pending:false}
  };
  let v = 0;
  function render(){
    document.getElementById('cs-aside').innerHTML = 'cache='+(state.aside.cache??'∅')+', db='+state.aside.db+'<br>'+state.aside.log.slice(-3).join('<br>');
    document.getElementById('cs-thru').innerHTML = 'cache='+(state.thru.cache??'∅')+', db='+state.thru.db+'<br>'+state.thru.log.slice(-3).join('<br>');
    document.getElementById('cs-back').innerHTML = 'cache='+(state.back.cache??'∅')+', db='+state.back.db+(state.back.pending?' (pending flush)':'')+'<br>'+state.back.log.slice(-3).join('<br>');
  }
  window.csWrite = ()=>{
    v++;
    const nv = 'v'+v;
    // cache-aside: write DB, invalidate cache
    state.aside.db = nv; state.aside.cache = null; state.aside.log.push('write '+nv+': db ok, cache invalidated');
    // write-through: cache and DB synchronously
    state.thru.cache = nv; state.thru.db = nv; state.thru.log.push('write '+nv+': cache ok + db ok');
    // write-back: cache only, async flush
    state.back.cache = nv; state.back.pending = true; state.back.log.push('write '+nv+': cache ok, db pending');
    setTimeout(()=>{ if(state.back.cache === nv){ state.back.db = nv; state.back.pending = false; state.back.log.push('flushed '+nv+' to db'); render(); } }, 1500);
    render();
  };
  window.csRead = ()=>{
    state.aside.log.push('read: '+(state.aside.cache !== null ? 'cache hit '+state.aside.cache : 'miss → db '+state.aside.db+' (fill)'));
    if(state.aside.cache === null) state.aside.cache = state.aside.db;
    state.thru.log.push('read: cache '+state.thru.cache);
    state.back.log.push('read: cache '+state.back.cache);
    render();
  };
  window.csCrash = ()=>{
    state.aside.cache = null; state.aside.log.push('CRASH: cache lost (db safe)');
    state.thru.cache = null; state.thru.log.push('CRASH: cache lost (db safe)');
    const lost = state.back.pending ? state.back.cache : null;
    state.back.cache = null;
    state.back.log.push('CRASH: cache lost'+(lost?' (lost write '+lost+'!)':''));
    state.back.pending = false;
    render();
  };
  window.csReset = ()=>{
    v = 0;
    state.aside = {cache:null, db:'v0', log:[]};
    state.thru = {cache:null, db:'v0', log:[]};
    state.back = {cache:null, db:'v0', log:[], pending:false};
    render();
  };
  render();
})();
</script>

<h2>Pitfalls every cache designer hits</h2>

<h3>Cache stampede (thundering herd)</h3>
<p>A popular cache key expires. Suddenly 10,000 requests miss simultaneously and all hit the database. The DB falls over. Mitigations: lock around cache fills (only one request rebuilds), early refresh (refresh before expiry while still serving stale), or probabilistic expiry.</p>

<h3>Cache penetration</h3>
<p>Attackers hit your system with random keys that don't exist. Every request misses cache and hits the database. Mitigation: cache the "not found" answer too, with short TTL.</p>

<h3>Cache breakdown</h3>
<p>One specific hot key expires and floods the DB before refilling. Mitigations: never expire hot keys, refresh in background, or use a write-through pattern for them.</p>

<h3>Stale data</h3>
<p>The DB has new data; the cache has old. User sees the old. The classic invalidation problem. Two approaches: short TTLs (eventual consistency, simpler), or explicit invalidation on write (consistent, more complex).</p>

<div class="callout warn">
<strong>The hidden bug</strong>
You cached a list of 100 user IDs. A user is deleted. The cache still has the old list. A user is added. The cache is missing them. Bulk lists are notoriously hard to keep fresh. Either invalidate aggressively or re-design to fetch IDs from DB and only cache per-ID.
</div>

<h2>What to actually cache</h2>
<p>Look for queries that:</p>
<ul>
<li>Are read often, written rarely.</li>
<li>Are expensive to compute (joins, aggregations).</li>
<li>Are the same for many users.</li>
</ul>
<p>Don't cache things that are different per request, change every second, or are cheap to compute. Caching everything is a real anti-pattern.</p>

<h2>Reasonable defaults</h2>
<table>
<tr><th>Data type</th><th>TTL</th><th>Strategy</th></tr>
<tr><td>User profile</td><td>10 min</td><td>Cache-aside, invalidate on update</td></tr>
<tr><td>Product catalog</td><td>1 hour</td><td>Cache-aside</td></tr>
<tr><td>Session</td><td>30 min sliding</td><td>Write-through</td></tr>
<tr><td>Authentication token</td><td>5 min</td><td>Cache-aside, never longer than token</td></tr>
<tr><td>Computed feed</td><td>1 min</td><td>Cache-aside, eventual consistency</td></tr>
</table>

<p>Caching is one of those topics where the basic ideas are easy but the operational nuance is everything. Start with cache-aside. Watch for stampedes. Plan invalidation explicitly. Most outage stories involving "the cache" are actually stories of weak invalidation strategies.</p>
"""
}

TOPICS["cache-eviction-policies"] = {
    "summary": "Caches have limited memory. When full, you must evict something. The eviction policy decides what gets thrown out and is one of the highest-leverage tuning knobs in your system.",
    "keywords": "LRU LFU FIFO TTL cache eviction policy",
    "body": """
<h2>Why eviction matters</h2>
<p>A cache is a finite-size store. The point is to keep the most useful data in memory. As new data comes in and the cache fills up, something must leave. The eviction policy decides what.</p>
<p>A bad eviction policy can wreck a cache's hit rate. Worst case, the cache evicts hot data and keeps cold data. Now every request misses, and the cache adds latency without saving any work.</p>

<h2>The classic policies</h2>

<h3>LRU (Least Recently Used)</h3>
<p>Throw out the item that was accessed longest ago. The most popular default for a reason: it tracks "still being used" well. If something has been read in the last few minutes, keep it. If nothing has touched it in an hour, it's probably done.</p>
<p>Implementation: a doubly-linked list combined with a hash map. Each access moves the item to the front of the list; eviction removes from the back. O(1) for both ops.</p>

<h3>LFU (Least Frequently Used)</h3>
<p>Throw out the item that has been accessed fewest times. Better than LRU when access frequency is the right signal (not recency). The classic example: the home page is hit a million times an hour and would be wrongly evicted by LRU during a quiet stretch.</p>
<p>Cost: tracking frequencies has overhead, and "popular long ago" items can stick around forever (the cold start problem). Modern variants (LFU with aging, TinyLFU) fix this.</p>

<h3>FIFO (First In, First Out)</h3>
<p>Evict whatever entered the cache first. Simple, fast, but ignores how often items are used. Rare in real caches.</p>

<h3>Random</h3>
<p>Evict a random item. Sounds dumb, but at very high speeds with similar access distributions it performs surprisingly close to LRU and uses no extra memory. Used in some HW caches.</p>

<h3>TTL (Time To Live)</h3>
<p>Not really an eviction policy on its own; rather a time-based expiry. Each item has a max age. After that, it's gone whether memory is full or not. Combined with LRU/LFU for the eviction-on-pressure decision.</p>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <text x="350" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">LRU CACHE: ACCESS UPDATES POSITION</text>

  <text x="60" y="70" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">Initial</text>
  <rect x="120" y="55" width="60" height="34" rx="5" fill="#11141b" stroke="#22d3ee"/>
  <text x="150" y="76" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="12">A</text>
  <rect x="190" y="55" width="60" height="34" rx="5" fill="#11141b" stroke="#22d3ee"/>
  <text x="220" y="76" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="12">B</text>
  <rect x="260" y="55" width="60" height="34" rx="5" fill="#11141b" stroke="#22d3ee"/>
  <text x="290" y="76" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="12">C</text>
  <rect x="330" y="55" width="60" height="34" rx="5" fill="#11141b" stroke="#22d3ee"/>
  <text x="360" y="76" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="12">D</text>
  <text x="450" y="76" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">A is most recent</text>

  <text x="60" y="130" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">Access C</text>
  <rect x="120" y="115" width="60" height="34" rx="5" fill="#11141b" stroke="#22d3ee"/>
  <text x="150" y="136" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="12">C</text>
  <rect x="190" y="115" width="60" height="34" rx="5" fill="#11141b" stroke="#22d3ee"/>
  <text x="220" y="136" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="12">A</text>
  <rect x="260" y="115" width="60" height="34" rx="5" fill="#11141b" stroke="#22d3ee"/>
  <text x="290" y="136" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="12">B</text>
  <rect x="330" y="115" width="60" height="34" rx="5" fill="#11141b" stroke="#22d3ee"/>
  <text x="360" y="136" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="12">D</text>
  <text x="450" y="136" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">C moves to front</text>

  <text x="60" y="190" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">Insert E</text>
  <rect x="120" y="175" width="60" height="34" rx="5" fill="#11141b" stroke="#34d399"/>
  <text x="150" y="196" text-anchor="middle" fill="#34d399" font-family="JetBrains Mono,monospace" font-size="12">E</text>
  <rect x="190" y="175" width="60" height="34" rx="5" fill="#11141b" stroke="#22d3ee"/>
  <text x="220" y="196" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="12">C</text>
  <rect x="260" y="175" width="60" height="34" rx="5" fill="#11141b" stroke="#22d3ee"/>
  <text x="290" y="196" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="12">A</text>
  <rect x="330" y="175" width="60" height="34" rx="5" fill="#11141b" stroke="#22d3ee"/>
  <text x="360" y="196" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="12">B</text>
  <rect x="400" y="175" width="60" height="34" rx="5" fill="#11141b" stroke="#f87171" stroke-dasharray="3 3"/>
  <text x="430" y="196" text-anchor="middle" fill="#f87171" font-family="JetBrains Mono,monospace" font-size="12">D ✗</text>
  <text x="490" y="196" fill="#f87171" font-family="Inter,sans-serif" font-size="11">D evicted</text>
</svg>
<div class="caption">LRU keeps the recently used at the front. The oldest gets evicted when space runs out.</div>
</div>

<div class="simulation">
  <div class="sim-title">Try it: LRU vs LFU vs FIFO on the same access pattern</div>
  <div class="sim-desc">Three caches of size 4 receive the same sequence. Generate a skewed pattern (some keys are hot) and see hit rates diverge.</div>
  <div class="sim-canvas" id="ev-canvas">
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px">
      <div><div style="text-align:center;font-weight:700;color:#7c5cff;margin-bottom:6px">LRU</div><div id="ev-lru" style="font-family:JetBrains Mono,monospace;font-size:13px;background:#0f1219;padding:10px;border-radius:6px;min-height:140px"></div></div>
      <div><div style="text-align:center;font-weight:700;color:#22d3ee;margin-bottom:6px">LFU</div><div id="ev-lfu" style="font-family:JetBrains Mono,monospace;font-size:13px;background:#0f1219;padding:10px;border-radius:6px;min-height:140px"></div></div>
      <div><div style="text-align:center;font-weight:700;color:#34d399;margin-bottom:6px">FIFO</div><div id="ev-fifo" style="font-family:JetBrains Mono,monospace;font-size:13px;background:#0f1219;padding:10px;border-radius:6px;min-height:140px"></div></div>
    </div>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;margin-top:10px">
      <div style="text-align:center"><span class="sim-pill blue">Hit rate: <span id="ev-lru-hr">0%</span></span></div>
      <div style="text-align:center"><span class="sim-pill blue">Hit rate: <span id="ev-lfu-hr">0%</span></span></div>
      <div style="text-align:center"><span class="sim-pill blue">Hit rate: <span id="ev-fifo-hr">0%</span></span></div>
    </div>
    <div style="margin-top:14px;font-size:12px;color:#9aa3b2">Last access: <span id="ev-last" style="font-family:JetBrains Mono,monospace;color:#22d3ee">-</span></div>
  </div>
  <div class="sim-controls">
    <button class="sim-btn primary" onclick="evRun('skewed')">Run skewed (hot keys)</button>
    <button class="sim-btn" onclick="evRun('uniform')">Run uniform</button>
    <button class="sim-btn" onclick="evRun('scan')">Run scan</button>
    <button class="sim-btn" onclick="evReset()">Reset</button>
  </div>
</div>
<script>
(function(){
  const SIZE = 4;
  const state = { lru: [], lfuItems: {}, lfu: [], fifo: [], hits: {lru:0,lfu:0,fifo:0}, total: 0, busy:false };
  function lruAccess(k){
    const i = state.lru.indexOf(k);
    if(i>=0){ state.lru.splice(i,1); state.lru.unshift(k); state.hits.lru++; return 'hit'; }
    if(state.lru.length>=SIZE) state.lru.pop();
    state.lru.unshift(k); return 'miss';
  }
  function lfuAccess(k){
    if(state.lfuItems[k]){ state.lfuItems[k].count++; state.lfuItems[k].last = state.total; state.hits.lfu++; return 'hit'; }
    if(state.lfu.length >= SIZE){
      let evict = state.lfu[0];
      for(const x of state.lfu){
        if(state.lfuItems[x].count < state.lfuItems[evict].count) evict = x;
        else if(state.lfuItems[x].count === state.lfuItems[evict].count && state.lfuItems[x].last < state.lfuItems[evict].last) evict = x;
      }
      state.lfu.splice(state.lfu.indexOf(evict),1);
      delete state.lfuItems[evict];
    }
    state.lfu.push(k);
    state.lfuItems[k] = {count:1, last: state.total};
    return 'miss';
  }
  function fifoAccess(k){
    if(state.fifo.includes(k)){ state.hits.fifo++; return 'hit'; }
    if(state.fifo.length >= SIZE) state.fifo.shift();
    state.fifo.push(k);
    return 'miss';
  }
  function render(lastKey){
    document.getElementById('ev-lru').innerHTML = state.lru.map((k,i)=>'<div style="padding:3px 8px;background:'+(i===0?'#7c5cff':'#1f2430')+';color:'+(i===0?'#fff':'#e7ecf3')+';margin-bottom:3px;border-radius:3px">'+k+'</div>').join('') || '<div style="color:#6b7280">empty</div>';
    document.getElementById('ev-lfu').innerHTML = state.lfu.map(k=>'<div style="padding:3px 8px;background:#1f2430;color:#e7ecf3;margin-bottom:3px;border-radius:3px;display:flex;justify-content:space-between"><span>'+k+'</span><span style="color:#22d3ee;font-size:11px">×'+state.lfuItems[k].count+'</span></div>').join('') || '<div style="color:#6b7280">empty</div>';
    document.getElementById('ev-fifo').innerHTML = state.fifo.map((k,i)=>'<div style="padding:3px 8px;background:'+(i===0?'#34d399':'#1f2430')+';color:'+(i===0?'#0b0d12':'#e7ecf3')+';margin-bottom:3px;border-radius:3px">'+k+'</div>').join('') || '<div style="color:#6b7280">empty</div>';
    const pct = (n)=>state.total>0?Math.round(n/state.total*100)+'%':'0%';
    document.getElementById('ev-lru-hr').textContent = pct(state.hits.lru);
    document.getElementById('ev-lfu-hr').textContent = pct(state.hits.lfu);
    document.getElementById('ev-fifo-hr').textContent = pct(state.hits.fifo);
    if(lastKey !== undefined) document.getElementById('ev-last').textContent = 'access(' + lastKey + ')';
  }
  function genPattern(kind){
    const seq = [];
    for(let i=0;i<60;i++){
      if(kind==='skewed'){ seq.push(Math.random() < 0.7 ? ['A','B','C'][Math.floor(Math.random()*3)] : ['D','E','F','G','H'][Math.floor(Math.random()*5)]); }
      else if(kind==='uniform'){ seq.push('ABCDEFGH'[Math.floor(Math.random()*8)]); }
      else { seq.push(String.fromCharCode(65 + (i%10))); }
    }
    return seq;
  }
  window.evRun = (kind)=>{
    if(state.busy) return; state.busy=true;
    evReset(true);
    const seq = genPattern(kind);
    let i = 0;
    const tick = ()=>{
      if(i>=seq.length){ state.busy=false; return; }
      const k = seq[i++];
      state.total++;
      lruAccess(k); lfuAccess(k); fifoAccess(k);
      render(k);
      setTimeout(tick, 90);
    };
    tick();
  };
  window.evReset = (skipBusy)=>{
    if(!skipBusy && state.busy) return;
    state.lru=[]; state.lfu=[]; state.lfuItems={}; state.fifo=[];
    state.hits={lru:0,lfu:0,fifo:0}; state.total=0;
    render('');
  };
  evReset();
})();
</script>

<h2>Modern algorithms worth knowing</h2>
<p><strong>ARC (Adaptive Replacement Cache).</strong> Balances recency and frequency. Used by ZFS. Patented (originally), but the patent has expired.</p>
<p><strong>TinyLFU and W-TinyLFU.</strong> The current state of the art for in-memory caches. Used by Caffeine (Java) and other modern caches. Excellent hit rates with low memory overhead.</p>
<p><strong>2Q.</strong> Two queues, one for first-time hits, one for repeat hits. Promotes from short to long. Decent compromise.</p>

<h2>How to actually choose</h2>
<table>
<tr><th>Workload</th><th>Best policy</th></tr>
<tr><td>General purpose web cache</td><td>LRU (or W-TinyLFU)</td></tr>
<tr><td>Highly skewed access (a few hot items)</td><td>LFU or W-TinyLFU</td></tr>
<tr><td>Time-windowed data</td><td>TTL primary, LRU secondary</td></tr>
<tr><td>Streaming / scan-heavy</td><td>Random or FIFO (LRU performs poorly)</td></tr>
</table>

<div class="callout tip">
<strong>Sizing the cache</strong>
The right cache size is roughly the size of your hot working set. Watch hit rate as cache grows. Once doubling memory only nudges hit rate up by 1-2%, you've hit the curve's knee. Spending more is mostly waste.
</div>

<h2>Redis defaults</h2>
<p>Redis offers <code>noeviction</code> (default; refuses writes when full), <code>allkeys-lru</code>, <code>allkeys-lfu</code>, <code>volatile-lru</code> (only items with a TTL), and a few more. For a general cache, <code>allkeys-lru</code> is a sensible starting point. Set <code>maxmemory</code> and let Redis manage the rest.</p>
"""
}

TOPICS["distributed-caching"] = {
    "summary": "When one cache node is not enough, you spread the cache across many. Sharding by key, dealing with hot keys, and surviving node failures are the three main concerns.",
    "keywords": "distributed cache redis cluster memcached sharding",
    "body": """
<h2>Why distribute the cache</h2>
<p>One Redis instance can hold tens of GBs in memory and serve hundreds of thousands of ops per second. Plenty for many systems. But once you cross those limits, or once you need redundancy in case the cache box dies, you split the cache across multiple nodes.</p>

<h2>The two distribution strategies</h2>
<p><strong>Client-side sharding.</strong> The application chooses which node to talk to (often via consistent hashing). Simple, no extra hops, but every client must know the topology. Memcached works this way.</p>
<p><strong>Server-side cluster.</strong> The cache nodes form a cluster. The client sends to any node; the cluster routes internally if needed. Redis Cluster, DynamoDB DAX. More moving parts, easier client.</p>

<h2>Hot keys</h2>
<p>The single biggest problem in distributed caches. One key gets 10x more traffic than all others combined (think: the front-page article). The node owning that key is overloaded, the rest are idle.</p>
<p>Mitigations:</p>
<ul>
<li><strong>Key replication.</strong> Store hot keys on multiple nodes. Reads can hit any of them.</li>
<li><strong>Local cache layer.</strong> Cache hot keys in the application process for a few seconds. Massive read volume becomes local.</li>
<li><strong>Key splitting.</strong> Append a random suffix when reading (<code>article:42:rand0</code> through <code>article:42:rand9</code>) and write to all variants. Spreads the load.</li>
</ul>

<h2>What happens when a node dies</h2>
<p>Two scenarios.</p>
<p><strong>Cache is just a performance layer.</strong> Losing a node means a temporary spike in DB queries while keys re-warm on other nodes. Annoying, survivable.</p>
<p><strong>Cache holds critical data with no DB backing.</strong> Now data is gone forever. Don't do this. Always treat the cache as derivable from a source of truth.</p>
<p>Production caches usually run with replicas (Redis Sentinel or Cluster) so a node failure triggers failover, not data loss.</p>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <text x="350" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">DISTRIBUTED CACHE WITH CONSISTENT HASHING</text>

  <rect x="40" y="80" width="120" height="50" rx="8" fill="#11141b" stroke="#7c5cff"/>
  <text x="100" y="110" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">App tier</text>

  <rect x="240" y="60" width="100" height="40" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="290" y="85" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="12">Node A</text>

  <rect x="240" y="115" width="100" height="40" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="290" y="140" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="12">Node B</text>

  <rect x="240" y="170" width="100" height="40" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="290" y="195" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="12">Node C</text>

  <rect x="430" y="60" width="100" height="40" rx="6" fill="#161a23" stroke="#7c5cff" stroke-dasharray="4 4"/>
  <text x="480" y="85" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">replica A</text>

  <rect x="430" y="115" width="100" height="40" rx="6" fill="#161a23" stroke="#7c5cff" stroke-dasharray="4 4"/>
  <text x="480" y="140" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">replica B</text>

  <rect x="430" y="170" width="100" height="40" rx="6" fill="#161a23" stroke="#7c5cff" stroke-dasharray="4 4"/>
  <text x="480" y="195" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">replica C</text>

  <line x1="160" y1="100" x2="240" y2="80" stroke="#22d3ee" marker-end="url(#dcA)"/>
  <line x1="160" y1="105" x2="240" y2="135" stroke="#22d3ee" marker-end="url(#dcA)"/>
  <line x1="160" y1="115" x2="240" y2="190" stroke="#22d3ee" marker-end="url(#dcA)"/>

  <line x1="340" y1="80" x2="430" y2="80" stroke="#7c5cff" stroke-dasharray="3 3"/>
  <line x1="340" y1="135" x2="430" y2="135" stroke="#7c5cff" stroke-dasharray="3 3"/>
  <line x1="340" y1="190" x2="430" y2="190" stroke="#7c5cff" stroke-dasharray="3 3"/>

  <text x="400" y="240" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">key → consistent hash → node owner; replica takes over on failure</text>

  <defs><marker id="dcA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#22d3ee"/></marker></defs>
</svg>
<div class="caption">Each key lives on its primary node and a replica. Consistent hashing decides ownership.</div>
</div>

<div class="simulation">
  <div class="sim-title">Try it: hot key vs key splitting</div>
  <div class="sim-desc">Send 1000 reads, 80% to a single hot key. Watch one node burn. Then turn on key splitting and watch the load smooth out across nodes.</div>
  <div class="sim-canvas">
    <div style="display:flex;gap:14px;flex-wrap:wrap;align-items:center">
      <span class="sim-stat"><span class="lbl">Mode</span><span class="val" id="dc-mode">no splitting</span></span>
      <span class="sim-stat warn"><span class="lbl">Hottest node</span><span class="val" id="dc-hot">-</span></span>
    </div>
    <div id="dc-nodes" style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:14px"></div>
  </div>
  <div class="sim-controls">
    <button class="sim-btn primary" onclick="dcRun(false)">Run 1000 reqs (no splitting)</button>
    <button class="sim-btn" onclick="dcRun(true)">Run 1000 reqs (with splitting)</button>
    <button class="sim-btn" onclick="dcReset()">Reset</button>
  </div>
</div>
<script>
(function(){
  let nodes = [0,0,0,0];
  function hash(s){ let h = 2166136261; for(let i=0;i<s.length;i++){ h = (h ^ s.charCodeAt(i))*16777619 >>> 0; } return h; }
  function render(){
    const max = Math.max(1, ...nodes);
    document.getElementById('dc-nodes').innerHTML = nodes.map((n,i)=>{
      const pct = Math.round(n/max*100);
      return '<div style="background:#0e1117;border:1px solid #1a1f2b;border-radius:8px;padding:8px"><div style="color:#22d3ee;font-weight:700">Node '+i+'</div><div style="color:#9aa3b2;font-size:12px">'+n+' reqs</div><div style="height:6px;background:#1f2430;border-radius:3px;margin-top:6px"><div style="height:6px;width:'+pct+'%;background:'+(n===max?'#f87171':'#34d399')+';border-radius:3px"></div></div></div>';
    }).join('');
    const hot = nodes.indexOf(Math.max(...nodes));
    document.getElementById('dc-hot').textContent = nodes.every(n=>n===0) ? '-' : 'Node '+hot+' ('+Math.round(100*Math.max(...nodes)/nodes.reduce((a,b)=>a+b,1))+'% of load)';
  }
  window.dcRun = (split)=>{
    nodes = [0,0,0,0];
    document.getElementById('dc-mode').textContent = split ? 'with key splitting' : 'no splitting';
    for(let i=0;i<1000;i++){
      let key;
      if(Math.random() < 0.8){
        // hot key
        if(split){ key = 'article:42:r'+Math.floor(Math.random()*16); }
        else { key = 'article:42'; }
      } else {
        key = 'article:'+Math.floor(Math.random()*1000);
      }
      nodes[hash(key)%4]++;
    }
    render();
  };
  window.dcReset = ()=>{ nodes=[0,0,0,0]; document.getElementById('dc-mode').textContent='no splitting'; render(); };
  render();
})();
</script>

<h2>Redis vs Memcached: the eternal question</h2>
<table>
<tr><th></th><th>Redis</th><th>Memcached</th></tr>
<tr><td>Data structures</td><td>Strings, hashes, lists, sets, sorted sets, streams</td><td>Strings only</td></tr>
<tr><td>Persistence</td><td>Optional (RDB, AOF)</td><td>None</td></tr>
<tr><td>Replication</td><td>Built-in</td><td>Client-side or via add-ons</td></tr>
<tr><td>Pub/Sub</td><td>Yes</td><td>No</td></tr>
<tr><td>Performance</td><td>Single-threaded, ~100K ops/sec</td><td>Multi-threaded, can scale a single node</td></tr>
<tr><td>Use case</td><td>General purpose, cache + queue + leaderboards</td><td>Plain key-value cache</td></tr>
</table>
<p>Today, Redis wins almost every "we need a cache" decision. Memcached is still around for very simple, very high-throughput scenarios.</p>

<div class="callout tip">
<strong>The first thing to monitor</strong>
Hit rate. Cache hit rate is the single most important cache metric. If it drops, your DB load goes up and latency follows. Alert on hit rate below threshold (say 90% for production). Investigate before performance degrades visibly.
</div>

<h2>Common architectures</h2>
<p><strong>Single Redis with replica.</strong> Plenty for most teams. Redis Sentinel handles failover.</p>
<p><strong>Redis Cluster.</strong> 3-6+ shards, each with a replica. Scales out as needed.</p>
<p><strong>Tiered cache.</strong> In-process cache (per-app instance) plus Redis. Hot keys served from process; warm keys from Redis. Best latency, cost in complexity.</p>

<p>Distributed caching is one of those topics where the implementation looks fine until traffic shifts and you discover hot keys, replication lag, or a missed invalidation. Build for failure modes from day one. Monitor hit rate. Have a runbook for "cache is down".</p>
"""
}
