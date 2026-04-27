TOPICS = {}

TOPICS["sql-vs-nosql"] = {
    "summary": "SQL gives you structure, joins, and ACID. NoSQL gives you flexibility, scale, and schema freedom. You pick by access pattern and growth profile, not by religion.",
    "keywords": "SQL NoSQL database relational document key value column graph",
    "body": """
<h2>The decision that shapes everything</h2>
<p>The database is the heart of your system. Picking the wrong one early is a mistake you pay for daily. The first decision is rarely "which product" but "which family". SQL or NoSQL? Even within NoSQL, which kind?</p>

<h2>SQL (relational) databases</h2>
<p>Relational databases organize data into tables with strict schemas. Rows are linked by foreign keys. SQL (Structured Query Language) lets you join, filter, aggregate, and transact across them. Postgres, MySQL, Oracle, SQL Server are the headliners. They have been the default for forty years for good reason.</p>
<p><strong>Strengths:</strong></p>
<ul>
<li>ACID transactions across multiple tables.</li>
<li>Powerful querying. JOINs, GROUP BY, window functions, full-text search.</li>
<li>Strict schemas catch errors at write time, not query time.</li>
<li>Mature tooling. Decades of indexes, optimizers, monitoring.</li>
</ul>
<p><strong>Weaknesses:</strong></p>
<ul>
<li>Hard to scale horizontally. Sharding a relational DB is doable but painful.</li>
<li>Schema changes (migrations) on huge tables are operationally tricky.</li>
<li>Some workloads (graphs, time series, blob storage) fit poorly.</li>
</ul>

<h2>NoSQL: four distinct families</h2>
<p>"NoSQL" is a marketing term that hides four very different things. Confusing them is common.</p>

<div class="diagram">
<svg viewBox="0 0 700 320" xmlns="http://www.w3.org/2000/svg">
  <text x="350" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">FOUR NoSQL FAMILIES</text>

  <rect x="40" y="60" width="150" height="110" rx="10" fill="#11141b" stroke="#7c5cff"/>
  <text x="115" y="85" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="13" font-weight="700">Key-Value</text>
  <text x="115" y="105" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Redis</text>
  <text x="115" y="120" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">DynamoDB</text>
  <text x="115" y="145" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="10">Sessions, caches</text>
  <text x="115" y="160" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="10">Lookup by key</text>

  <rect x="210" y="60" width="150" height="110" rx="10" fill="#11141b" stroke="#22d3ee"/>
  <text x="285" y="85" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="13" font-weight="700">Document</text>
  <text x="285" y="105" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">MongoDB</text>
  <text x="285" y="120" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">CouchDB</text>
  <text x="285" y="145" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="10">Nested JSON</text>
  <text x="285" y="160" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="10">Flexible schema</text>

  <rect x="380" y="60" width="150" height="110" rx="10" fill="#11141b" stroke="#34d399"/>
  <text x="455" y="85" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="13" font-weight="700">Wide-Column</text>
  <text x="455" y="105" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Cassandra</text>
  <text x="455" y="120" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">HBase, Bigtable</text>
  <text x="455" y="145" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="10">Massive scale</text>
  <text x="455" y="160" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="10">Time-series, logs</text>

  <rect x="550" y="60" width="120" height="110" rx="10" fill="#11141b" stroke="#fbbf24"/>
  <text x="610" y="85" text-anchor="middle" fill="#fbbf24" font-family="Inter,sans-serif" font-size="13" font-weight="700">Graph</text>
  <text x="610" y="105" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Neo4j</text>
  <text x="610" y="120" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Neptune</text>
  <text x="610" y="145" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="10">Relationships</text>
  <text x="610" y="160" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="10">Friend-of-friend</text>

  <text x="350" y="220" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">Each family solves a different access pattern. Pick by query shape.</text>

  <rect x="100" y="240" width="500" height="50" rx="8" fill="#11141b" stroke="#7c5cff"/>
  <text x="350" y="260" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13" font-weight="700">SQL (relational)</text>
  <text x="350" y="278" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Postgres, MySQL · Joins, transactions, mature · Default choice</text>
</svg>
<div class="caption">Five database families to know. SQL is still the default for most workloads.</div>
</div>

<h3>Key-value stores</h3>
<p>Store: a key maps to a blob of data. Get by key, set by key. That's it. Redis, Memcached (in memory), DynamoDB (durable). Built for fast lookups at huge scale. Bad at anything that requires querying by value.</p>

<h3>Document stores</h3>
<p>Store: each record is a JSON-like document. Schema is flexible per document. MongoDB, CouchDB, Firestore. Good when records have nested structure or differ in shape (e.g., a product catalog where each category has different attributes).</p>

<h3>Wide-column stores</h3>
<p>Store: each row can have wildly different columns. Optimized for write-heavy workloads at planet scale. Cassandra, HBase, Bigtable. Used by Netflix, Apple, big telcos. Great for time series, event logs, sensor data. Cumbersome for ad-hoc queries.</p>

<h3>Graph databases</h3>
<p>Store: nodes and edges. Querying friend-of-friend relationships, fraud rings, dependency chains. Neo4j is the reference. Niche but unbeatable for the right problem.</p>

<h2>The honest selection guide</h2>
<table>
<tr><th>Need</th><th>Pick</th></tr>
<tr><td>You're building a SaaS app and don't know yet</td><td>Postgres. Default. You will not regret it.</td></tr>
<tr><td>You need ACID across multiple records</td><td>SQL.</td></tr>
<tr><td>Cache or session store</td><td>Redis.</td></tr>
<tr><td>Hierarchical or flexible product data</td><td>MongoDB or Postgres with JSONB.</td></tr>
<tr><td>Billions of writes per day, time-ordered</td><td>Cassandra.</td></tr>
<tr><td>Social graphs or recommendations</td><td>Graph DB.</td></tr>
<tr><td>Massive read fanout, eventually consistent OK</td><td>DynamoDB or Cassandra.</td></tr>
<tr><td>Search across text</td><td>Elasticsearch (alongside the primary DB).</td></tr>
</table>

<div class="callout tip">
<strong>The boring advice</strong>
Most teams should start with Postgres and stay there for a long time. It handles JSON now (JSONB), full-text search, geospatial, even time-series with extensions. Add NoSQL when you have a clear, measured access pattern that Postgres can't serve well, not because NoSQL is in the news.
</div>

<h2>The "polyglot persistence" reality</h2>
<p>Mature systems use multiple databases. The orders table in Postgres for ACID. Redis for sessions and rate limit counters. Elasticsearch for search. Cassandra for click events. Each tool for its job. This adds operational complexity, but it stops happening when you try to force one DB to do everything.</p>

<p>Pick by access pattern (how will you query?), scale (how big will it grow?), and consistency need (does staleness hurt?). Not by what's trendy. The boring database is usually the right one.</p>
"""
}

TOPICS["database-indexing"] = {
    "summary": "An index is the difference between scanning a million rows and reading three. Get good at indexes and your queries get 1000x faster. Get bad at them and your writes get 10x slower.",
    "keywords": "index B-tree hash index database query performance",
    "body": """
<h2>The book analogy that actually works</h2>
<p>Imagine a 1000-page book without an index. You want to find every mention of "consistent hashing". Your only option is to read every page. With an index at the back, you flip to "C", find "consistent hashing → page 412", and you're done. The book itself didn't change. The index is a separate, sorted lookup that points into the book.</p>
<p>A database index is exactly that. A separate data structure, sorted on one or more columns, that points to the actual rows. Queries that use the index go from O(N) (read every row) to O(log N) (binary search in a tree).</p>

<h2>The B-tree (the default index)</h2>
<p>Most relational databases use a B-tree (specifically a B+ tree). It is a balanced tree where each node holds many keys and points to children. Lookups, range scans, insertions, and deletions are all O(log N).</p>
<p>For a table with 100M rows, a B-tree is about 4-5 levels deep. A point lookup is 4-5 reads. Without the index, it would be 100M reads. The factor is roughly twenty million. That is what an index buys you.</p>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <rect x="280" y="30" width="140" height="40" rx="6" fill="#11141b" stroke="#7c5cff"/>
  <text x="350" y="55" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="13">[40, 80]</text>

  <rect x="100" y="120" width="140" height="40" rx="6" fill="#11141b" stroke="#7c5cff"/>
  <text x="170" y="145" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="13">[10, 25]</text>
  <rect x="280" y="120" width="140" height="40" rx="6" fill="#11141b" stroke="#7c5cff"/>
  <text x="350" y="145" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="13">[55, 70]</text>
  <rect x="460" y="120" width="140" height="40" rx="6" fill="#11141b" stroke="#7c5cff"/>
  <text x="530" y="145" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="13">[90, 95]</text>

  <rect x="40" y="210" width="80" height="35" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="80" y="232" text-anchor="middle" fill="#22d3ee" font-family="JetBrains Mono,monospace" font-size="12">5,7,9</text>
  <rect x="130" y="210" width="80" height="35" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="170" y="232" text-anchor="middle" fill="#22d3ee" font-family="JetBrains Mono,monospace" font-size="12">12,18</text>
  <rect x="220" y="210" width="80" height="35" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="260" y="232" text-anchor="middle" fill="#22d3ee" font-family="JetBrains Mono,monospace" font-size="12">28,33</text>
  <rect x="310" y="210" width="80" height="35" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="350" y="232" text-anchor="middle" fill="#22d3ee" font-family="JetBrains Mono,monospace" font-size="12">42,50</text>
  <rect x="400" y="210" width="80" height="35" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="440" y="232" text-anchor="middle" fill="#22d3ee" font-family="JetBrains Mono,monospace" font-size="12">58,65</text>
  <rect x="490" y="210" width="80" height="35" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="530" y="232" text-anchor="middle" fill="#22d3ee" font-family="JetBrains Mono,monospace" font-size="12">72,77</text>

  <line x1="320" y1="70" x2="170" y2="120" stroke="#6b7280"/>
  <line x1="350" y1="70" x2="350" y2="120" stroke="#6b7280"/>
  <line x1="380" y1="70" x2="530" y2="120" stroke="#6b7280"/>
  <line x1="140" y1="160" x2="80" y2="210" stroke="#6b7280"/>
  <line x1="170" y1="160" x2="170" y2="210" stroke="#6b7280"/>
  <line x1="200" y1="160" x2="260" y2="210" stroke="#6b7280"/>
  <line x1="320" y1="160" x2="350" y2="210" stroke="#6b7280"/>
  <line x1="350" y1="160" x2="440" y2="210" stroke="#6b7280"/>
  <line x1="380" y1="160" x2="530" y2="210" stroke="#6b7280"/>

  <text x="350" y="270" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Looking up 50: root → 40-80 branch → 42,50. Three reads instead of N.</text>
</svg>
<div class="caption">B-tree shape. Each level narrows the search. 4 levels handle billions of rows.</div>
</div>

<div class="simulation">
  <div class="sim-title">Try it: full scan vs B-tree lookup</div>
  <div class="sim-desc">Search for an ID in a 1 million row table. Watch how many rows each strategy reads. The B-tree is built once and you reap the benefit forever.</div>
  <div class="sim-canvas">
    <div style="display:flex;gap:14px;flex-wrap:wrap">
      <span class="sim-stat warn"><span class="lbl">Full scan rows read</span><span class="val" id="ix-scan">-</span></span>
      <span class="sim-stat good"><span class="lbl">B-tree rows read</span><span class="val" id="ix-tree">-</span></span>
      <span class="sim-stat"><span class="lbl">Speedup</span><span class="val" id="ix-spd">-</span></span>
    </div>
    <div style="margin-top:12px">
      <input type="range" min="100" max="1000000" step="100" value="42000" id="ix-target" oninput="ixRun()" style="width:100%">
      <div style="display:flex;justify-content:space-between;color:#9aa3b2;font-size:12px"><span>looking for ID:</span><span id="ix-tval">42000</span></div>
    </div>
    <div style="display:flex;gap:8px;margin-top:14px;align-items:flex-end;height:80px">
      <div style="flex:1"><div style="background:#fbbf24;height:80px;border-radius:4px"></div><div style="text-align:center;color:#9aa3b2;font-size:11px;margin-top:4px">SCAN</div></div>
      <div style="flex:1"><div id="ix-bar-tree" style="background:#34d399;height:0px;border-radius:4px"></div><div style="text-align:center;color:#9aa3b2;font-size:11px;margin-top:4px">B-TREE</div></div>
    </div>
  </div>
</div>
<script>
(function(){
  window.ixRun = ()=>{
    const target = parseInt(document.getElementById('ix-target').value);
    document.getElementById('ix-tval').textContent = target.toLocaleString();
    const total = 1000000;
    const scanRows = target; // sequential, scan stops when found
    const treeRows = Math.max(1, Math.ceil(Math.log2(total)));
    document.getElementById('ix-scan').textContent = scanRows.toLocaleString();
    document.getElementById('ix-tree').textContent = treeRows;
    document.getElementById('ix-spd').textContent = Math.round(scanRows/treeRows).toLocaleString()+'x';
    document.getElementById('ix-bar-tree').style.height = Math.max(2, Math.round(80*treeRows/scanRows))+'px';
  };
  ixRun();
})();
</script>

<h2>Other index types</h2>
<ul>
<li><strong>Hash index.</strong> O(1) point lookups. Cannot do range queries. Great for caches, useless for "WHERE age &gt; 30".</li>
<li><strong>Bitmap index.</strong> Compact for low-cardinality columns (gender, status flag). Heavy on writes; common in data warehouses.</li>
<li><strong>Inverted index.</strong> Used by full-text search. Maps each word to the documents that contain it. Elasticsearch's bread and butter.</li>
<li><strong>GiST / GIN.</strong> Postgres specialty indexes for geospatial, JSONB, arrays.</li>
</ul>

<h2>Composite indexes and column order</h2>
<p>An index can cover multiple columns. <code>CREATE INDEX ON orders (user_id, created_at)</code>. The order matters. This index helps queries on <code>user_id</code> alone or <code>user_id + created_at</code>, but not <code>created_at</code> alone. Why? Because the tree is sorted by the leftmost column first.</p>
<p>Rule of thumb: put the most-filtered column first, then the next-most-filtered, etc. Equality columns before range columns.</p>

<h2>The cost of indexes</h2>
<p>Indexes are not free. Every index speeds up reads on its columns and slows down every write to the table. INSERTs, UPDATEs, and DELETEs must update every relevant index. A table with twelve indexes will write thirteen times (the row plus all indexes) on every change.</p>
<p>This means: index for the queries you actually run. Stale or unused indexes are pure cost. Most databases have tools to identify them (Postgres has <code>pg_stat_user_indexes</code>).</p>

<div class="callout warn">
<strong>The classic trap</strong>
A junior engineer adds an index to make one query fast. Then another. Then five more. The table slows to a crawl on writes. Indexes must earn their keep. Audit them quarterly.
</div>

<h2>Reading EXPLAIN like a senior</h2>
<p>The EXPLAIN command shows the query plan. Three things to look for:</p>
<ul>
<li><strong>Sequential scan</strong> on a big table is usually a problem. Means no useful index.</li>
<li><strong>Index scan</strong> is good. Index range scan even better for ranges.</li>
<li><strong>Rows estimate vs actual</strong>. If they diverge, the optimizer is making bad choices. Run ANALYZE.</li>
</ul>
<p>EXPLAIN is the single most useful database skill. Spend an afternoon learning it for your database and you will pay back the time within a month.</p>

<h2>Covering indexes</h2>
<p>If an index includes every column the query needs (in the index or as INCLUDE columns), the database does not even need to read the row. The whole query is satisfied from the index. This can be 10x faster.</p>
<p>Example: <code>SELECT user_id, status FROM orders WHERE user_id = 42</code>. An index on <code>(user_id) INCLUDE (status)</code> serves the whole query without touching the table.</p>

<p>Indexing is the single highest-leverage skill in database performance work. The good news: 80% of the value comes from understanding B-trees, composite indexes, and EXPLAIN. The other 20% takes years. Start with the 80%.</p>
"""
}

TOPICS["database-sharding"] = {
    "summary": "When one machine cannot hold your data, you split it across many. Sharding sounds simple. The actual choice of shard key, the resharding strategy, and the cross-shard queries are where systems live or die.",
    "keywords": "sharding partitioning horizontal scaling database",
    "body": """
<h2>Why we split data</h2>
<p>A single database server has limits. CPU. RAM. Disk. Network. At some point, even the biggest machine you can buy cannot keep up. Sharding splits the data across multiple machines, each holding a slice of the whole. Each query goes to the shard that owns the relevant data.</p>
<p>Sharding is the heavy artillery of horizontal scale. It works, and it is also a pain to operate. You do not shard until you have to.</p>

<h2>The mechanics</h2>
<p>A shard is a partition of the data on its own machine (or cluster). To know which shard owns a row, you compute a function of the row's key. The choice of that function is the choice that decides everything.</p>

<h3>Range-based sharding</h3>
<p>Split by ranges of the key. Users 1-1M on shard A, 1M-2M on shard B, etc. Easy to implement. Easy to do range queries within a shard. The downside: hot spots. If the latest users are the most active (very common), the newest shard is overloaded while older ones are idle.</p>

<h3>Hash-based sharding</h3>
<p>Apply a hash function to the key, take modulo N. Spreads load uniformly. The cost: you destroy ordering. Range queries (give me users from 1M to 2M) now hit every shard. And reshuffling when N changes is brutal.</p>

<h3>Directory-based sharding</h3>
<p>A lookup service tracks which shard owns which key. Maximum flexibility, you can rebalance at will. The lookup service becomes a bottleneck and a single point of failure if you are not careful.</p>

<h3>Geo-based sharding</h3>
<p>Shard by user location. EU users on EU shards, US users on US shards. Helps with data residency laws and reduces latency for users near their shard. Cross-region queries are the cost.</p>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <text x="350" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">SHARDED DATABASE</text>

  <rect x="280" y="55" width="140" height="40" rx="6" fill="#11141b" stroke="#7c5cff"/>
  <text x="350" y="80" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">Application</text>

  <rect x="280" y="110" width="140" height="36" rx="6" fill="#161a23" stroke="#22d3ee"/>
  <text x="350" y="133" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="12">Shard router</text>

  <line x1="350" y1="146" x2="120" y2="180" stroke="#6b7280"/>
  <line x1="350" y1="146" x2="280" y2="180" stroke="#6b7280"/>
  <line x1="350" y1="146" x2="420" y2="180" stroke="#6b7280"/>
  <line x1="350" y1="146" x2="580" y2="180" stroke="#6b7280"/>

  <ellipse cx="120" cy="220" rx="60" ry="20" fill="none" stroke="#34d399" stroke-width="1.5"/>
  <text x="120" y="225" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Shard 1</text>
  <text x="120" y="255" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">user_id 0–25M</text>

  <ellipse cx="280" cy="220" rx="60" ry="20" fill="none" stroke="#34d399" stroke-width="1.5"/>
  <text x="280" y="225" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Shard 2</text>
  <text x="280" y="255" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">25M–50M</text>

  <ellipse cx="420" cy="220" rx="60" ry="20" fill="none" stroke="#34d399" stroke-width="1.5"/>
  <text x="420" y="225" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Shard 3</text>
  <text x="420" y="255" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">50M–75M</text>

  <ellipse cx="580" cy="220" rx="60" ry="20" fill="none" stroke="#34d399" stroke-width="1.5"/>
  <text x="580" y="225" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Shard 4</text>
  <text x="580" y="255" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">75M–100M</text>
</svg>
<div class="caption">A shard router decides which shard owns each row by hashing or ranging the key.</div>
</div>

<div class="simulation">
  <div class="sim-title">Try it: route keys to shards, then reshard</div>
  <div class="sim-desc">Add keys with hash routing. Then add a shard and watch how many keys get remapped (this is exactly the pain consistent hashing tries to solve).</div>
  <div class="sim-canvas">
    <div id="sh-grid" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px"></div>
    <div style="display:flex;gap:14px;margin-top:14px;flex-wrap:wrap">
      <span class="sim-stat"><span class="lbl">Total keys</span><span class="val" id="sh-k">0</span></span>
      <span class="sim-stat"><span class="lbl">Shards</span><span class="val" id="sh-n">4</span></span>
      <span class="sim-stat warn"><span class="lbl">Last reshard moved</span><span class="val" id="sh-mv">-</span></span>
    </div>
  </div>
  <div class="sim-controls">
    <button class="sim-btn primary" onclick="shAdd(50)">Add 50 keys</button>
    <button class="sim-btn" onclick="shAddShard()">Add a shard</button>
    <button class="sim-btn danger" onclick="shReset()">Reset</button>
  </div>
</div>
<script>
(function(){
  let n = 4, keys = [];
  function hash(s){ let h = 2166136261; for(let i=0;i<s.length;i++){ h = (h ^ s.charCodeAt(i))*16777619 >>> 0; } return h; }
  function shardOf(k, n){ return hash(k) % n; }
  function render(){
    const g = document.getElementById('sh-grid');
    let html = '';
    const counts = new Array(n).fill(0);
    for(const k of keys) counts[shardOf(k, n)]++;
    for(let i=0;i<n;i++){
      html += '<div style="background:#0e1117;border:1px solid #1a1f2b;border-radius:8px;padding:8px;text-align:center"><div style="color:#34d399;font-weight:700">Shard '+i+'</div><div style="color:#9aa3b2;font-size:13px;margin-top:4px">'+counts[i]+' keys</div></div>';
    }
    g.innerHTML = html;
    document.getElementById('sh-k').textContent = keys.length;
    document.getElementById('sh-n').textContent = n;
  }
  window.shAdd = (count)=>{ for(let i=0;i<count;i++) keys.push('key-'+Math.random().toString(36).slice(2,9)); render(); };
  window.shAddShard = ()=>{
    let moved = 0;
    const oldN = n;
    n = n + 1;
    for(const k of keys){ if(shardOf(k, oldN) !== shardOf(k, n)) moved++; }
    document.getElementById('sh-mv').textContent = moved+' / '+keys.length+' ('+(keys.length?Math.round(100*moved/keys.length):0)+'%)';
    render();
  };
  window.shReset = ()=>{ n = 4; keys = []; document.getElementById('sh-mv').textContent = '-'; render(); };
  render();
})();
</script>

<h2>Picking the shard key</h2>
<p>This is the most important choice in your sharded system. A bad shard key haunts you for years.</p>
<p>Good shard keys have:</p>
<ul>
<li><strong>High cardinality:</strong> many distinct values. Country code (200 values) is a bad shard key for a global app.</li>
<li><strong>Even distribution:</strong> no single value dominates. User_id is usually fine. Tenant_id is fine if tenants are similar size; disastrous if you have one whale tenant.</li>
<li><strong>Locality of access:</strong> queries the user makes naturally hit one shard. If you shard by user_id, "show me all my orders" stays on one shard.</li>
</ul>
<p>Bad shard keys: anything that creates hot spots (today's date, auto-incrementing IDs, status flags). Anything where a single user maps to multiple shards (random UUID per row, when queries always group by user).</p>

<h2>Cross-shard queries are expensive</h2>
<p>Once you shard, any query that does not include the shard key must hit every shard, gather results, and merge. This is called scatter-gather. It costs the latency of the slowest shard plus coordination overhead. Avoid where possible. Design your access patterns so common queries land on one shard.</p>

<h2>Resharding: the part nobody warns you about</h2>
<p>You started with 4 shards. You're at 90% capacity. You want to go to 8. Now what?</p>
<p>Naive hash mod N means changing N from 4 to 8 reshuffles roughly half the data. While the system is live. Customers expect their queries to keep working. This is where consistent hashing comes in (next topic). It limits the data movement to roughly 1/N of the total. Most production systems use it.</p>
<p>Even with consistent hashing, resharding is one of the riskiest operations you do. Practice it before you need it.</p>

<div class="callout warn">
<strong>Don't shard prematurely</strong>
Modern databases on a single machine handle terabytes and tens of thousands of QPS. Vertical scaling, read replicas, and good indexes solve 90% of "we need to shard" conversations. Shard when your numbers say so, not when your architect crush says so.
</div>

<h2>Functional sharding (different data on different DBs)</h2>
<p>An older but still useful pattern: put different tables on different DBs. Users on one, orders on another, analytics on a third. Easier than sharding within a table, often enough on its own. Often a stepping stone before you need real sharding.</p>

<h2>Real-world examples</h2>
<p>Instagram shards by user ID. Each user's photos all live on the same shard, so loading a profile is one-shard. Discord shards messages by channel ID, because most queries scope to a channel. Slack shards workspaces; cross-workspace queries are rare. The shard key always tracks the dominant access pattern.</p>

<p>Sharding solves real scale problems and creates new operational ones. Pick the shard key carefully. Design queries to respect it. Plan resharding before you need it. The patterns above will cover 90% of what you'll see in practice.</p>
"""
}

TOPICS["database-replication"] = {
    "summary": "Replication makes copies of your data on other machines. It buys you availability, read scale, and disaster recovery. It also creates the most subtle bugs in distributed systems.",
    "keywords": "replication master slave leader follower replica database",
    "body": """
<h2>Why we replicate</h2>
<p>If your database is on one machine and that machine dies, you are down. If the disk corrupts, you may lose data. If a region has an outage, your global users are stuck. Replication solves all three by keeping copies on other machines.</p>
<p>Three goals, often overlapping:</p>
<ol>
<li><strong>Availability.</strong> When one node dies, traffic continues on a replica.</li>
<li><strong>Read scale.</strong> Reads can hit any replica, multiplying read capacity.</li>
<li><strong>Disaster recovery.</strong> A replica in another region survives a regional outage.</li>
</ol>

<h2>The basic patterns</h2>

<h3>Single-leader (master-slave) replication</h3>
<p>One node is the leader. All writes go to the leader. The leader streams its changes to followers. Reads can be served by any node.</p>
<p><strong>Pro:</strong> simple. Easy to reason about. Good consistency on the leader.</p>
<p><strong>Con:</strong> writes are bottlenecked by leader capacity. If the leader dies, you need a failover.</p>
<p>This is the default for Postgres, MySQL, MongoDB, and most relational databases. Production-grade for most workloads.</p>

<h3>Multi-leader replication</h3>
<p>Multiple nodes accept writes. They sync with each other. Used in geo-distributed setups (one leader per region, lower write latency).</p>
<p><strong>Pro:</strong> low-latency writes from any region. No single bottleneck.</p>
<p><strong>Con:</strong> conflicts when two leaders accept writes to the same row simultaneously. Resolution is complex (last-write-wins, vector clocks, custom logic).</p>

<h3>Leaderless replication</h3>
<p>Every node accepts writes. Clients write to several nodes (W) and read from several nodes (R). If R + W &gt; N (total replicas), you are guaranteed to read the latest. Cassandra and Dynamo use this.</p>
<p><strong>Pro:</strong> high availability. No leader to fail.</p>
<p><strong>Con:</strong> tunable consistency comes with mental overhead. Application logic gets harder.</p>

<div class="diagram">
<svg viewBox="0 0 700 320" xmlns="http://www.w3.org/2000/svg">
  <text x="350" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">SINGLE-LEADER REPLICATION</text>

  <rect x="280" y="60" width="140" height="50" rx="8" fill="#11141b" stroke="#7c5cff" stroke-width="2"/>
  <text x="350" y="80" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="13" font-weight="700">LEADER</text>
  <text x="350" y="98" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">accepts writes</text>

  <rect x="80" y="180" width="140" height="50" rx="8" fill="#11141b" stroke="#22d3ee"/>
  <text x="150" y="200" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="13" font-weight="700">Replica 1</text>
  <text x="150" y="218" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">read-only</text>

  <rect x="280" y="180" width="140" height="50" rx="8" fill="#11141b" stroke="#22d3ee"/>
  <text x="350" y="200" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="13" font-weight="700">Replica 2</text>
  <text x="350" y="218" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">read-only</text>

  <rect x="480" y="180" width="140" height="50" rx="8" fill="#11141b" stroke="#22d3ee"/>
  <text x="550" y="200" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="13" font-weight="700">Replica 3</text>
  <text x="550" y="218" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">read-only</text>

  <line x1="350" y1="110" x2="150" y2="180" stroke="#7c5cff" marker-end="url(#repArrow)"/>
  <line x1="350" y1="110" x2="350" y2="180" stroke="#7c5cff" marker-end="url(#repArrow)"/>
  <line x1="350" y1="110" x2="550" y2="180" stroke="#7c5cff" marker-end="url(#repArrow)"/>
  <text x="350" y="155" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="11">replication log</text>

  <text x="60" y="270" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">App writes here →</text>
  <text x="350" y="290" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">App reads can hit any replica</text>

  <defs>
    <marker id="repArrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#7c5cff"/></marker>
  </defs>
</svg>
<div class="caption">Single-leader replication. Writes funnel to one node, reads spread across many.</div>
</div>

<div class="simulation">
  <div class="sim-title">Try it: replication lag and stale reads</div>
  <div class="sim-desc">Write a value to the leader. Adjust the lag. Read from a replica and see when you actually get the new value back.</div>
  <div class="sim-canvas">
    <div style="display:flex;gap:14px;flex-wrap:wrap;align-items:center">
      <div class="sim-slider" style="min-width:240px">Replica lag (ms): <span id="rep-lag-v">300</span><input type="range" min="0" max="2000" step="50" value="300" id="rep-lag" oninput="document.getElementById('rep-lag-v').textContent=this.value"></div>
      <span class="sim-stat"><span class="lbl">Leader value</span><span class="val" id="rep-leader">v0</span></span>
      <span class="sim-stat warn"><span class="lbl">Replica value</span><span class="val" id="rep-rep">v0</span></span>
    </div>
    <div class="sim-log" id="rep-log"></div>
  </div>
  <div class="sim-controls">
    <button class="sim-btn primary" onclick="repWrite()">Write to leader</button>
    <button class="sim-btn" onclick="repRead()">Read from replica</button>
    <button class="sim-btn" onclick="repReadL()">Read from leader</button>
    <button class="sim-btn danger" onclick="repReset()">Reset</button>
  </div>
</div>
<script>
(function(){
  let v = 0, leader = 'v0', replica = 'v0';
  function log(m, color){ const el = document.getElementById('rep-log'); el.innerHTML += '<div style="color:'+(color||'#9aa3b2')+'">'+m+'</div>'; el.scrollTop = el.scrollHeight; }
  function render(){ document.getElementById('rep-leader').textContent = leader; document.getElementById('rep-rep').textContent = replica; }
  window.repWrite = ()=>{
    v++;
    leader = 'v'+v;
    log('WRITE leader='+leader, '#7c5cff');
    const lag = parseInt(document.getElementById('rep-lag').value);
    const newVal = leader;
    setTimeout(()=>{ replica = newVal; render(); log('replica caught up to '+newVal+' (after '+lag+'ms lag)', '#34d399'); }, lag);
    render();
  };
  window.repRead = ()=>{ log('READ replica → '+replica + (replica !== leader ? '  (STALE!)' : '  (fresh)'), replica !== leader ? '#f87171' : '#34d399'); };
  window.repReadL = ()=>{ log('READ leader → '+leader, '#34d399'); };
  window.repReset = ()=>{ v=0; leader='v0'; replica='v0'; document.getElementById('rep-log').innerHTML=''; render(); };
  render();
})();
</script>

<h2>Sync vs async replication</h2>
<p><strong>Synchronous:</strong> the leader waits for replicas to acknowledge before confirming the write to the client. Stronger durability. Higher write latency. If a replica is down, writes stall.</p>
<p><strong>Asynchronous:</strong> the leader confirms immediately and pushes to replicas in the background. Fast writes. Risk: if the leader dies before replicas catch up, you lose recent writes.</p>
<p><strong>Semi-synchronous:</strong> wait for at least one replica. The pragmatic middle.</p>
<p>Most production systems use async replication for read replicas and synchronous (or quorum-based) replication for high-stakes writes.</p>

<h2>Replication lag and what it does to your app</h2>
<p>Async replicas are always slightly behind. Usually milliseconds, sometimes seconds, occasionally minutes when a replica is overwhelmed. Your application can read its own write from one replica and not see it. Classic bug:</p>
<ol>
<li>User updates their profile photo.</li>
<li>Write goes to leader.</li>
<li>App redirects user to profile page.</li>
<li>Profile page reads from a replica. Replica is 200ms behind.</li>
<li>User sees their old photo. Looks like the update failed.</li>
</ol>
<p>Mitigations: read-your-writes consistency (route same-user reads to the leader briefly after a write), session-level routing, or just reading from the leader for the post-write screen.</p>

<h2>Failover</h2>
<p>When the leader dies, one replica must be promoted. Steps:</p>
<ol>
<li>Detect the failure (heartbeats, health checks).</li>
<li>Pick the replica with the latest data.</li>
<li>Reconfigure clients to send writes to the new leader.</li>
<li>Stop the old leader from accepting writes if it comes back (split-brain).</li>
</ol>
<p>Each step has failure modes. Automated failover (Patroni for Postgres, Orchestrator for MySQL, MongoDB's replica set elections) is essential at scale. Manual failover at 3 AM is a humbling experience you should not need to repeat.</p>

<div class="callout warn">
<strong>Split brain</strong>
If the old leader and new leader both think they are the leader (network partition heals weirdly), they accept conflicting writes. Quorum-based election (more than half the nodes must agree) prevents this.
</div>

<h2>What to remember</h2>
<p>Replication gives you availability and read scale at the cost of complexity and possibly stale reads. Single-leader is the safest default. Multi-leader and leaderless are powerful but require thinking about conflict resolution. Failover is when your design gets tested. Plan and rehearse it.</p>
"""
}

TOPICS["consistent-hashing"] = {
    "summary": "Consistent hashing distributes data across nodes so that adding or removing one node moves only 1/N of the keys. It is the trick that makes elastic clusters and content delivery networks possible.",
    "keywords": "consistent hashing partitioning resharding load distribution",
    "body": """
<h2>The problem with plain hash mod N</h2>
<p>You have N servers. To pick which server owns a key, you compute <code>hash(key) % N</code>. Simple. Fast. Correct.</p>
<p>Now you add a server. N goes from 4 to 5. <code>hash(key) % 4</code> and <code>hash(key) % 5</code> give different answers for almost every key. You have to re-shuffle roughly 80% of your data. While the system is running. With users complaining.</p>
<p>This is fine for a textbook. It is unacceptable in production. Consistent hashing fixes it.</p>

<h2>The hash ring</h2>
<p>Imagine a ring numbered from 0 to a huge number (2^32, say). Each server gets a position on the ring, picked by hashing its name. Each key gets a position on the ring, picked by hashing the key. To find which server owns a key, you walk clockwise from the key's position until you hit a server.</p>

<div class="diagram">
<svg viewBox="0 0 700 320" xmlns="http://www.w3.org/2000/svg">
  <text x="350" y="25" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">CONSISTENT HASH RING</text>

  <circle cx="350" cy="170" r="120" fill="none" stroke="#2a3142" stroke-width="2"/>

  <!-- Servers -->
  <circle cx="350" cy="50" r="14" fill="#7c5cff"/>
  <text x="350" y="40" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11" font-weight="700">A</text>

  <circle cx="470" cy="170" r="14" fill="#7c5cff"/>
  <text x="495" y="175" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11" font-weight="700">B</text>

  <circle cx="350" cy="290" r="14" fill="#7c5cff"/>
  <text x="350" y="312" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11" font-weight="700">C</text>

  <circle cx="230" cy="170" r="14" fill="#7c5cff"/>
  <text x="205" y="175" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="11" font-weight="700">D</text>

  <!-- Keys -->
  <circle cx="410" cy="80" r="6" fill="#22d3ee"/>
  <text x="430" y="78" fill="#22d3ee" font-family="JetBrains Mono,monospace" font-size="11">key1 → B</text>

  <circle cx="440" cy="240" r="6" fill="#22d3ee"/>
  <text x="455" y="245" fill="#22d3ee" font-family="JetBrains Mono,monospace" font-size="11">key2 → C</text>

  <circle cx="270" cy="105" r="6" fill="#22d3ee"/>
  <text x="180" y="103" fill="#22d3ee" font-family="JetBrains Mono,monospace" font-size="11">key3 → A</text>

  <circle cx="285" cy="220" r="6" fill="#22d3ee"/>
  <text x="170" y="225" fill="#22d3ee" font-family="JetBrains Mono,monospace" font-size="11">key4 → C</text>

  <text x="350" y="170" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">walk clockwise</text>
  <text x="350" y="186" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">to next server</text>
</svg>
<div class="caption">Servers and keys placed on the same ring. Each key belongs to the next server clockwise.</div>
</div>

<h2>Why this is better</h2>
<p>Add a new server E. Place it on the ring. Only the keys that were going to fall between E's position and the next server clockwise need to move. Roughly 1/N of the data, where N is the new server count.</p>
<p>Remove server B. Its keys now go to the next server clockwise. Again, only B's slice moves. The other N-1 servers are unaffected.</p>
<p>This is the property that makes consistent hashing magical. Resharding is bounded. You move just enough data, and the rest of the system keeps humming.</p>

<div class="simulation">
  <div class="sim-title">Try it: add and remove nodes, watch the remap cost</div>
  <div class="sim-desc">Compare hash-mod-N (everything moves) with consistent hashing (only one slice moves) when the cluster changes.</div>
  <div class="sim-canvas" id="ch-canvas">
    <svg viewBox="0 0 700 320" id="ch-svg" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:700px;display:block;margin:auto"></svg>
  </div>
  <div class="sim-controls">
    <button class="sim-btn primary" onclick="chAddNode()">Add node</button>
    <button class="sim-btn danger" onclick="chRemoveNode()">Remove node</button>
    <button class="sim-btn" onclick="chReset()">Reset</button>
    <span class="sim-stat"><span class="lbl">Nodes</span><span class="val" id="ch-stat-nodes">3</span></span>
    <span class="sim-stat"><span class="lbl">Keys</span><span class="val" id="ch-stat-keys">40</span></span>
    <span class="sim-stat warn"><span class="lbl">Last remap</span><span class="val" id="ch-stat-remap">0</span></span>
    <span class="sim-stat bad"><span class="lbl">If mod-N</span><span class="val" id="ch-stat-modn">0</span></span>
  </div>
</div>
<script>
(function(){
  const COLORS = ['#7c5cff','#22d3ee','#34d399','#fbbf24','#f87171','#a855f7','#ec4899','#14b8a6'];
  const state = { nodes: [], keys: [], assign: {}, prev: {} };
  function hash(s){ let h=2166136261; for(let i=0;i<s.length;i++){ h^=s.charCodeAt(i); h=Math.imul(h,16777619); } return (h>>>0)/0xFFFFFFFF; }
  function placeKeys(){
    state.keys = [];
    for(let i=0;i<40;i++){ state.keys.push({id:'k'+i, pos: hash('key-'+i+'-x')}); }
  }
  function placeNodes(n){
    state.nodes = [];
    for(let i=0;i<n;i++){ state.nodes.push({id: String.fromCharCode(65+i), pos: hash('node-'+i)}); }
    state.nodes.sort((a,b)=>a.pos-b.pos);
  }
  function assign(){
    const a={};
    for(const k of state.keys){
      let owner = state.nodes[0];
      for(const n of state.nodes){ if(n.pos >= k.pos){ owner = n; break; } }
      a[k.id] = owner.id;
    }
    return a;
  }
  function modN(n){
    const a={};
    state.keys.forEach((k,i)=>{ a[k.id] = state.nodes[i % n] ? state.nodes[i % n].id : null; });
    return a;
  }
  function render(){
    const svg = document.getElementById('ch-svg');
    const cx=350, cy=160, r=110;
    let html = '';
    html += '<circle cx="'+cx+'" cy="'+cy+'" r="'+r+'" fill="none" stroke="#2a3142" stroke-width="2"/>';
    state.nodes.forEach((n,i)=>{
      const ang = n.pos*2*Math.PI - Math.PI/2;
      const x = cx + Math.cos(ang)*r, y = cy + Math.sin(ang)*r;
      const c = COLORS[i % COLORS.length];
      html += '<circle cx="'+x+'" cy="'+y+'" r="14" fill="'+c+'" stroke="#fff" stroke-width="2"/>';
      html += '<text x="'+x+'" y="'+(y+4)+'" text-anchor="middle" fill="#fff" font-size="11" font-weight="700">'+n.id+'</text>';
    });
    state.keys.forEach(k=>{
      const ang = k.pos*2*Math.PI - Math.PI/2;
      const x = cx + Math.cos(ang)*(r-22), y = cy + Math.sin(ang)*(r-22);
      const ownerId = state.assign[k.id];
      const ownerIdx = state.nodes.findIndex(n=>n.id===ownerId);
      const c = ownerIdx >= 0 ? COLORS[ownerIdx % COLORS.length] : '#666';
      const moved = state.prev[k.id] && state.prev[k.id] !== ownerId;
      html += '<circle cx="'+x+'" cy="'+y+'" r="'+(moved?5:3.5)+'" fill="'+c+'"' + (moved?' stroke="#fff" stroke-width="2"':'') + '/>';
    });
    html += '<text x="'+cx+'" y="'+cy+'" text-anchor="middle" fill="#9aa3b2" font-size="11">consistent</text>';
    html += '<text x="'+cx+'" y="'+(cy+15)+'" text-anchor="middle" fill="#9aa3b2" font-size="11">hash ring</text>';
    svg.innerHTML = html;
    document.getElementById('ch-stat-nodes').textContent = state.nodes.length;
    document.getElementById('ch-stat-keys').textContent = state.keys.length;
  }
  function step(deltaNodes){
    const prev = {...state.assign};
    const prevN = state.nodes.length;
    placeNodes(state.nodes.length + deltaNodes);
    state.assign = assign();
    state.prev = prev;
    let moved = 0;
    for(const k of state.keys){ if(prev[k.id] && prev[k.id] !== state.assign[k.id]) moved++; }
    document.getElementById('ch-stat-remap').textContent = moved + '/' + state.keys.length;
    if(prevN > 0){
      const newModN = modN(state.nodes.length);
      const oldModN = (function(){ const a={}; state.keys.forEach((k,i)=>{ a[k.id] = (state.nodes[i % prevN] || {}).id; }); return a; })();
      let modMoved = 0;
      for(const k of state.keys){ if(oldModN[k.id] !== newModN[k.id]) modMoved++; }
      document.getElementById('ch-stat-modn').textContent = modMoved + '/' + state.keys.length;
    }
    render();
  }
  window.chAddNode = ()=>{ if(state.nodes.length < 8) step(+1); };
  window.chRemoveNode = ()=>{ if(state.nodes.length > 1) step(-1); };
  window.chReset = ()=>{ placeNodes(3); placeKeys(); state.assign = assign(); state.prev = {}; document.getElementById('ch-stat-remap').textContent='0'; document.getElementById('ch-stat-modn').textContent='0'; render(); };
  chReset();
})();
</script>

<h2>Virtual nodes (the practical refinement)</h2>
<p>The naive ring has a problem: the random positions of just a few servers can lead to uneven load. Server A might own a huge slice; server D might own a tiny one. Solution: each physical server is represented by many virtual nodes (vnodes) at different ring positions. With 100-256 vnodes per server, the load distribution evens out beautifully.</p>
<p>Bonus: when a server fails, its vnodes are scattered across the ring, so its load gets redistributed across all remaining servers, not concentrated on the next one.</p>

<h2>Where you actually see consistent hashing</h2>
<ul>
<li><strong>Distributed caches.</strong> Memcached clients use it so adding/removing cache nodes is cheap.</li>
<li><strong>NoSQL databases.</strong> Cassandra, DynamoDB, Riak use it for partitioning.</li>
<li><strong>Load balancers.</strong> Maglev hashing at Google routes connections so client-server affinity holds even when servers come and go.</li>
<li><strong>CDNs.</strong> Routing requests to the right edge cache.</li>
<li><strong>Sharded databases.</strong> Whenever you need elastic capacity.</li>
</ul>

<div class="callout tip">
<strong>The interview tip</strong>
Whenever a system design problem says "scale this cache" or "shard this data" or "we keep adding more servers", the answer almost always includes consistent hashing. Knowing why and being able to draw the ring diagram from memory is high-value interview prep.
</div>

<h2>Limits and refinements</h2>
<p>Consistent hashing is great but not magic. Two known issues:</p>
<ul>
<li><strong>Hot keys.</strong> If one key gets disproportionate traffic, the server owning it is overloaded no matter how cleanly you partition. Mitigations: replicate hot keys to multiple servers, partition by composite keys, or layer a cache.</li>
<li><strong>Heterogeneous servers.</strong> If your servers have different capacities, give the bigger ones more vnodes. Most libraries support weighted vnodes.</li>
</ul>

<h2>Other partitioning algorithms worth knowing</h2>
<p><strong>Rendezvous hashing.</strong> A simpler algorithm that gives similar properties without a ring. Each server scores each key (hash of key+server name) and the highest score wins. No need for a coordinator. Slightly less code, equally good distribution.</p>
<p><strong>Jump consistent hash.</strong> A small Google paper from 2014. Two integer arguments in, one bucket out. No memory overhead. Used at very large scale.</p>

<p>You may go years without implementing consistent hashing yourself. But understanding it lets you read any distributed system's docs and instantly grasp how it scales. That mental model is worth the small upfront investment.</p>
"""
}

TOPICS["normalization-denormalization"] = {
    "summary": "Normalization is about putting each fact in exactly one place. Denormalization is about putting it in many places to make reads fast. Pick by the read/write ratio you actually have, not by what the textbook says.",
    "keywords": "normalization denormalization schema design 1NF 2NF 3NF",
    "body": """
<h2>Two opposite philosophies</h2>
<p>Normalization is the discipline of removing duplication from your schema. Each fact (user's email, a product's price) lives in exactly one place. If that fact changes, you update one row. The trade-off: you need joins to assemble useful data.</p>
<p>Denormalization is the opposite. You store duplicate or computed data on purpose, because joins are too expensive. The trade-off: writes get harder. When the underlying fact changes, you have to update many rows.</p>
<p>Most production schemas live somewhere on the spectrum. Pure normalization is too slow. Pure denormalization is too error-prone. The art is knowing where to be.</p>

<h2>Normalization, in five minutes</h2>
<p>Codd's normal forms (1NF, 2NF, 3NF, BCNF) are the formal rules. The simplified version:</p>
<ul>
<li><strong>1NF:</strong> no repeating columns. Atomic values per cell. No comma-separated lists in one column.</li>
<li><strong>2NF:</strong> every non-key column depends on the whole primary key, not part of it.</li>
<li><strong>3NF:</strong> no transitive dependencies. Non-key columns depend only on the key, not on other non-key columns.</li>
</ul>
<p>For 95% of OLTP applications, getting to 3NF is enough. Don't memorize the rules; learn the smell. If you ever find yourself wanting to update the same fact in multiple rows, your schema is under-normalized.</p>

<h2>An example progression</h2>
<p>Imagine you have orders and want to store the customer's name on each order.</p>

<h3>Bad (denormalized for no reason)</h3>
<pre><code>orders(id, customer_name, customer_email, customer_address, items, total)</code></pre>
<p>If a customer changes their email, you update every order they ever placed. Worse, the customer table doesn't even exist. There's no source of truth.</p>

<h3>Normalized</h3>
<pre><code>customers(id, name, email, address)
orders(id, customer_id, total)
order_items(id, order_id, product_id, qty, price)</code></pre>
<p>Customer's email lives in one place. Joins assemble the order view.</p>

<h3>Smartly denormalized</h3>
<pre><code>customers(id, name, email, address)
orders(id, customer_id, customer_name_at_time_of_order, total, ...)
order_items(...)</code></pre>
<p>Why duplicate the name on the order? Because the order is a historical record. If the customer changes their name later, you still want to know what name was on the receipt. The duplication is intentional and immutable.</p>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <text x="180" y="30" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="14" font-weight="700">NORMALIZED</text>

  <rect x="60" y="50" width="240" height="50" rx="6" fill="#11141b" stroke="#7c5cff"/>
  <text x="180" y="70" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="12">customers</text>
  <text x="180" y="88" text-anchor="middle" fill="#9aa3b2" font-family="JetBrains Mono,monospace" font-size="11">id, name, email</text>

  <rect x="60" y="115" width="240" height="50" rx="6" fill="#11141b" stroke="#7c5cff"/>
  <text x="180" y="135" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="12">orders</text>
  <text x="180" y="153" text-anchor="middle" fill="#9aa3b2" font-family="JetBrains Mono,monospace" font-size="11">id, customer_id, total</text>

  <rect x="60" y="180" width="240" height="50" rx="6" fill="#11141b" stroke="#7c5cff"/>
  <text x="180" y="200" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="12">order_items</text>
  <text x="180" y="218" text-anchor="middle" fill="#9aa3b2" font-family="JetBrains Mono,monospace" font-size="11">id, order_id, product_id, qty</text>

  <text x="180" y="255" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">3-table join to render an order</text>

  <text x="520" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">DENORMALIZED VIEW</text>

  <rect x="400" y="50" width="240" height="180" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="520" y="75" text-anchor="middle" fill="#e7ecf3" font-family="JetBrains Mono,monospace" font-size="12">orders_view</text>
  <text x="420" y="100" fill="#9aa3b2" font-family="JetBrains Mono,monospace" font-size="11">id</text>
  <text x="420" y="118" fill="#9aa3b2" font-family="JetBrains Mono,monospace" font-size="11">customer_id</text>
  <text x="420" y="136" fill="#9aa3b2" font-family="JetBrains Mono,monospace" font-size="11">customer_name</text>
  <text x="420" y="154" fill="#9aa3b2" font-family="JetBrains Mono,monospace" font-size="11">customer_email</text>
  <text x="420" y="172" fill="#9aa3b2" font-family="JetBrains Mono,monospace" font-size="11">total</text>
  <text x="420" y="190" fill="#9aa3b2" font-family="JetBrains Mono,monospace" font-size="11">items_json</text>
  <text x="520" y="220" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">single read, no joins</text>
</svg>
<div class="caption">Same data, two shapes. Normalized for write integrity, denormalized for read speed.</div>
</div>

<h2>When to denormalize</h2>
<p>Denormalize when:</p>
<ul>
<li><strong>Reads vastly outnumber writes.</strong> A 1000:1 read:write ratio justifies precomputing materialized views.</li>
<li><strong>Joins are too expensive.</strong> Cross-shard joins, joins over huge tables, queries that hit the database 1000 times for one user view.</li>
<li><strong>You need historical accuracy.</strong> Order receipts, invoices, audit logs. Even after the source data changes, the historical record stays the same.</li>
<li><strong>You are using a NoSQL database.</strong> Document stores expect denormalized data; embed related data in the document.</li>
</ul>

<h2>Materialized views: the disciplined denormalization</h2>
<p>A materialized view is a denormalized table the database maintains for you. You declare the query; the DB stores the result and updates it on schedule (or on demand). Postgres, Oracle, and BigQuery all support them. You get the read speed of denormalization without writing the sync code.</p>

<div class="callout warn">
<strong>The denormalization trap</strong>
Every duplicated field needs to be kept in sync. If you forget one place, you get inconsistencies that show up six months later as "why does the user dashboard show a different name than the profile page?". Invest in tests and migration scripts whenever you denormalize.
</div>

<h2>NoSQL changes the math</h2>
<p>Document databases like MongoDB nudge you toward denormalization. Embedding the customer's name inside each order document is the natural shape. Joins are weak (or nonexistent). The trade-off is the same as before; you just pay it earlier and more often. Choose what to embed by reading patterns, not gut feel.</p>

<h2>The senior heuristic</h2>
<p>Start normalized. Measure. When a specific query is too slow, denormalize for that query. Track the duplications you introduce so future engineers know where to update. Resist the temptation to denormalize speculatively for performance you have not measured.</p>

<p>Database design is a long game. Schemas are sticky. Spend the time to get the basic shape right, allow for evolution, and remember: clean schemas keep dev teams happy and production stable for years.</p>
"""
}
