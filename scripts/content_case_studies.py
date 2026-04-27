"""Case studies: real interview-style design problems."""

TOPICS = {}

TOPICS["design-url-shortener"] = {
    "summary": "Design a URL shortener like Bitly. The classic system design warm-up. Looks simple, but it forces you to think about ID generation, write-heavy vs read-heavy traffic, caching, and analytics at scale.",
    "keywords": "url shortener bitly tinyurl base62 short url system design interview",
    "body": """
<h2>The problem</h2>
<p>Build a service where users paste a long URL and get back a short code. When someone hits the short URL, redirect them to the original. Stretch goals: analytics on clicks, custom aliases, expiration, link previews.</p>

<h2>Step 1: clarify and estimate</h2>
<p>In an interview, never start drawing boxes. Ask questions first. How many URLs created per day? How many redirects? How long are short codes? Custom aliases allowed? Analytics required?</p>
<p>Reasonable assumptions for the exercise: 100 million new URLs per month (about 40 per second), 100x reads vs writes (so 4000 redirects per second), 7-character codes, 5 year retention. That gives us roughly 6 billion URLs total. Each row maybe 500 bytes, so around 3 TB of storage over 5 years. Easy.</p>

<h2>Step 2: API</h2>
<pre><code>POST /shorten
  body: { "long_url": "https://...", "custom_alias": "..." }
  response: { "short_url": "https://sd.in/aB3xZ9k" }

GET /:code
  → 301 redirect to long URL</code></pre>

<h2>Step 3: short code generation</h2>
<p>Three real options.</p>

<h3>Hash and truncate</h3>
<p>MD5 the URL, take 7 base62 chars. Simple but collisions happen. You need to check the database for the existing code and retry on conflict, which adds a read on every write.</p>

<h3>Random + collision check</h3>
<p>Generate a random 7-char string, insert with unique constraint, retry on conflict. Probability of collision in 6 billion / 62^7 = 6 billion / 3.5 trillion is small, so retries are rare.</p>

<h3>Counter and base62 encode (recommended)</h3>
<p>Maintain a global counter. For each new URL, increment the counter, base62 encode the result. Six billion fits in 6 base62 chars; 62^7 is 3.5 trillion which gives us decades of runway. No collision check, no retry. The trick is making the counter scale — use a distributed ticket server like Twitter's Snowflake, or pre-allocate batches of IDs to each application server (server gets 1000 IDs at a time, hands them out locally).</p>

<div class="diagram">
<svg viewBox="0 0 800 380" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="800" height="380" fill="transparent"/>
  <text x="400" y="30" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">URL Shortener Architecture</text>

  <!-- Client -->
  <rect x="40" y="80" width="120" height="50" rx="8" fill="rgba(124,92,255,0.1)" stroke="#7c5cff" stroke-width="2"/>
  <text x="100" y="110" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Client</text>

  <!-- Load balancer -->
  <rect x="200" y="80" width="120" height="50" rx="8" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="2"/>
  <text x="260" y="110" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Load Balancer</text>

  <!-- App servers -->
  <rect x="360" y="60" width="120" height="40" rx="6" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
  <text x="420" y="85" text-anchor="middle" fill="#e6e8ee" font-size="12">App server 1</text>
  <rect x="360" y="110" width="120" height="40" rx="6" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
  <text x="420" y="135" text-anchor="middle" fill="#e6e8ee" font-size="12">App server 2</text>

  <!-- Counter -->
  <rect x="540" y="60" width="120" height="40" rx="6" fill="rgba(251,191,36,0.1)" stroke="#fbbf24" stroke-width="2"/>
  <text x="600" y="85" text-anchor="middle" fill="#e6e8ee" font-size="12">ID counter</text>

  <!-- Cache -->
  <rect x="540" y="120" width="120" height="40" rx="6" fill="rgba(251,191,36,0.1)" stroke="#fbbf24" stroke-width="2"/>
  <text x="600" y="145" text-anchor="middle" fill="#e6e8ee" font-size="12">Redis cache</text>

  <!-- DB -->
  <rect x="700" y="60" width="80" height="100" rx="6" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
  <text x="740" y="100" text-anchor="middle" fill="#e6e8ee" font-size="12">DB</text>
  <text x="740" y="120" text-anchor="middle" fill="#9aa3b2" font-size="10">(sharded</text>
  <text x="740" y="135" text-anchor="middle" fill="#9aa3b2" font-size="10">by code)</text>

  <!-- Analytics -->
  <rect x="360" y="220" width="200" height="50" rx="8" fill="rgba(124,92,255,0.1)" stroke="#7c5cff" stroke-width="2"/>
  <text x="460" y="240" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Kafka</text>
  <text x="460" y="258" text-anchor="middle" fill="#9aa3b2" font-size="11">(click events)</text>

  <rect x="600" y="220" width="180" height="50" rx="8" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="2"/>
  <text x="690" y="240" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Analytics warehouse</text>
  <text x="690" y="258" text-anchor="middle" fill="#9aa3b2" font-size="11">(BigQuery / ClickHouse)</text>

  <!-- Arrows -->
  <path d="M 160 105 L 200 105" stroke="#9aa3b2" stroke-width="2"/><polygon points="200,105 192,101 192,109" fill="#9aa3b2"/>
  <path d="M 320 100 L 360 80" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 320 110 L 360 130" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 480 80 L 540 80" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 480 130 L 540 140" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 660 140 L 700 110" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 480 130 L 460 220" stroke="#9aa3b2" stroke-width="1.5" stroke-dasharray="3,3"/>
  <path d="M 560 245 L 600 245" stroke="#9aa3b2" stroke-width="2"/><polygon points="600,245 592,241 592,249" fill="#9aa3b2"/>
</svg>
</div>

<h2>Step 4: storage</h2>
<p>Schema: <code>(short_code PRIMARY KEY, long_url, user_id, created_at, expires_at)</code>. Reads are exact-match on short_code, so a key-value store like DynamoDB, Cassandra, or even sharded MySQL works perfectly. Shard by hash of short_code so reads go to one node.</p>

<h2>Step 5: caching</h2>
<p>Reads are hugely skewed. The top 1 percent of links get 90 percent of clicks. Cache hot codes in Redis with a TTL. Cache hit rate over 95 percent is realistic, which means the database mostly handles writes plus the long tail of cold reads.</p>

<h2>Step 6: analytics</h2>
<p>On every click, fire an event to Kafka with code, timestamp, IP, user agent, referrer. A separate consumer aggregates these into a warehouse for click-count queries. Do not write analytics inline with the redirect — you want the redirect path to be as fast as possible.</p>

<h2>Step 7: things they will probe</h2>
<ul>
<li><strong>Custom aliases:</strong> Insert with the chosen code, fail on conflict, let user pick another.</li>
<li><strong>Expiration:</strong> Add expires_at. Background job removes expired rows, or check at read time.</li>
<li><strong>Abuse prevention:</strong> Rate limit by IP on POST. Reject blacklisted target domains. Scan for malware via a service like Google Safe Browsing.</li>
<li><strong>Hot keys:</strong> If one code goes massively viral, even Redis gets hot-keyed. Solution: replicate that key to multiple cache shards or move it to a CDN edge cache.</li>
</ul>
""",
}

TOPICS["design-twitter-feed"] = {
    "summary": "Design a Twitter-style news feed. The fanout-on-write vs fanout-on-read trade-off is the heart of every social media system. Get this right and you understand how feeds at scale actually work.",
    "keywords": "twitter feed news feed timeline fanout social media celebrity problem",
    "body": """
<h2>The problem</h2>
<p>Users post tweets. Users follow other users. When a user opens the app, show them a reverse-chronological feed of tweets from people they follow. Stretch: ranked feed, retweets, media, real-time updates.</p>

<h2>Numbers to reason about</h2>
<p>Assume 300 million daily active users, average 200 follows each, 100 million tweets per day, average user reads their feed 5 times a day. That is 1.5 billion feed reads daily, around 17 thousand per second. The write volume is much smaller (1000 tweets per second), but the read amplification is massive — every tweet might be shown to millions of followers.</p>

<h2>The two strategies</h2>

<h3>Fanout on read (pull model)</h3>
<p>When a user opens their feed, query "give me the latest tweets from the 200 people they follow", merge, sort, return. Simple and storage-efficient. Each tweet stored once. The downside is feed read is expensive — you are doing 200 queries on hot data and merging on the fly. At 17K reads per second, this kills your database.</p>

<h3>Fanout on write (push model)</h3>
<p>When a user posts, copy the tweet ID to the feed inboxes of every follower. Reading the feed is now just "give me the last 100 entries from my inbox", which is one fast query. Writes get expensive, especially for users with millions of followers. Storage explodes — a tweet from someone with 10 million followers takes 10 million inbox writes.</p>

<div class="diagram">
<svg viewBox="0 0 800 380" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="800" height="380" fill="transparent"/>
  <text x="400" y="28" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">Fanout on Read vs Fanout on Write</text>

  <!-- Left side: read fanout -->
  <text x="200" y="70" text-anchor="middle" fill="#22d3ee" font-size="14" font-weight="700">Fanout on Read</text>
  <circle cx="200" cy="120" r="22" fill="rgba(124,92,255,0.15)" stroke="#7c5cff" stroke-width="2"/>
  <text x="200" y="125" text-anchor="middle" fill="#e6e8ee" font-size="11">User</text>

  <text x="200" y="160" text-anchor="middle" fill="#9aa3b2" font-size="11">opens feed →</text>

  <g>
    <rect x="80" y="180" width="60" height="30" rx="4" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="1.5"/>
    <text x="110" y="200" text-anchor="middle" fill="#e6e8ee" font-size="11">user 1</text>
    <rect x="150" y="180" width="60" height="30" rx="4" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="1.5"/>
    <text x="180" y="200" text-anchor="middle" fill="#e6e8ee" font-size="11">user 2</text>
    <rect x="220" y="180" width="60" height="30" rx="4" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="1.5"/>
    <text x="250" y="200" text-anchor="middle" fill="#e6e8ee" font-size="11">user 3</text>
    <text x="320" y="200" fill="#9aa3b2" font-size="11">... 200 queries</text>
  </g>

  <text x="200" y="245" text-anchor="middle" fill="#9aa3b2" font-size="11">merge + sort</text>
  <rect x="140" y="260" width="120" height="30" rx="4" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="1.5"/>
  <text x="200" y="280" text-anchor="middle" fill="#22c55e" font-size="12" font-weight="600">feed</text>

  <text x="200" y="320" text-anchor="middle" fill="#fbbf24" font-size="11">✓ cheap writes</text>
  <text x="200" y="340" text-anchor="middle" fill="#ef4444" font-size="11">✗ expensive reads</text>

  <!-- Vertical divider -->
  <line x1="400" y1="60" x2="400" y2="350" stroke="#3a3f4b" stroke-dasharray="3,3"/>

  <!-- Right side: write fanout -->
  <text x="600" y="70" text-anchor="middle" fill="#22c55e" font-size="14" font-weight="700">Fanout on Write</text>

  <circle cx="600" cy="120" r="22" fill="rgba(124,92,255,0.15)" stroke="#7c5cff" stroke-width="2"/>
  <text x="600" y="125" text-anchor="middle" fill="#e6e8ee" font-size="11">posts</text>

  <text x="600" y="165" text-anchor="middle" fill="#9aa3b2" font-size="11">→ copy to all follower inboxes</text>

  <g>
    <rect x="460" y="190" width="60" height="22" rx="4" fill="rgba(124,92,255,0.1)"/>
    <rect x="530" y="190" width="60" height="22" rx="4" fill="rgba(124,92,255,0.1)"/>
    <rect x="600" y="190" width="60" height="22" rx="4" fill="rgba(124,92,255,0.1)"/>
    <rect x="670" y="190" width="60" height="22" rx="4" fill="rgba(124,92,255,0.1)"/>
    <rect x="460" y="218" width="60" height="22" rx="4" fill="rgba(124,92,255,0.1)"/>
    <rect x="530" y="218" width="60" height="22" rx="4" fill="rgba(124,92,255,0.1)"/>
    <rect x="600" y="218" width="60" height="22" rx="4" fill="rgba(124,92,255,0.1)"/>
    <rect x="670" y="218" width="60" height="22" rx="4" fill="rgba(124,92,255,0.1)"/>
  </g>

  <text x="600" y="270" text-anchor="middle" fill="#9aa3b2" font-size="11">read = SELECT inbox</text>
  <rect x="540" y="285" width="120" height="30" rx="4" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="1.5"/>
  <text x="600" y="305" text-anchor="middle" fill="#22c55e" font-size="12" font-weight="600">feed (instant)</text>

  <text x="600" y="335" text-anchor="middle" fill="#22c55e" font-size="11">✓ instant reads</text>
  <text x="600" y="350" text-anchor="middle" fill="#ef4444" font-size="11">✗ celebrity problem</text>
</svg>
</div>

<h2>The hybrid approach (what Twitter actually did)</h2>
<p>Use fanout on write for normal users (most people have under 1000 followers, fanout is cheap). For celebrities (millions of followers), use fanout on read instead. When a normal user reads their feed, they get most of it from their inbox plus a separate query against the small set of celebrities they follow, then merge.</p>

<p>The threshold is tunable. Twitter's old number was around 10K followers. Below that, fanout. Above, pull. This avoids the worst case of either model.</p>

<h2>Architecture</h2>
<p>Tweet service stores tweets in a sharded data store, sharded by user_id. User graph service stores follow relationships. Fanout service is a queue consumer that, on every tweet by a non-celebrity, pushes the tweet ID to each follower's inbox. Inbox is a per-user list capped at 800 entries (the typical max feed depth a user scrolls), stored in Redis or a similar fast KV store. Feed service reads inbox + celebrity tweets and assembles the response.</p>

<h2>Other interesting bits</h2>
<ul>
<li><strong>Feed size cap:</strong> Cap inboxes at a few hundred. Older tweets fall off; if a user wants ancient history, do a fallback query.</li>
<li><strong>Real-time updates:</strong> Use websockets or long-polling. New tweet from someone you follow pushes a notification or auto-prepends to the feed.</li>
<li><strong>Ranking:</strong> Reverse-chronological is easy. Engagement-ranked feeds (Twitter's "Home" tab) require a ML scoring service that re-ranks each pull. That is a whole other system.</li>
<li><strong>Media:</strong> Images and videos go to object storage (S3) with a CDN in front. Tweets only store the URL.</li>
</ul>
""",
}

TOPICS["design-rate-limiter"] = {
    "summary": "Design a distributed rate limiter that enforces limits across many servers in real time. The hard part is not the algorithm, it is making it consistent and fast across a fleet.",
    "keywords": "rate limiter distributed redis token bucket sliding window quota",
    "body": """
<h2>Problem</h2>
<p>Build a service that enforces rate limits like "1000 requests per minute per API key" across a fleet of API servers. Every request consults the limiter before being served. The limiter must be fast (sub-millisecond), accurate (no leaking past the limit), and survive failures.</p>

<h2>Requirements check</h2>
<p>Functional: enforce per-API-key, per-IP, per-user, per-endpoint limits. Different limits for different tiers. Return 429 with Retry-After when limited. Non-functional: sub-millisecond p99 latency, 100K+ requests per second, available even when one node fails.</p>

<h2>Where it lives</h2>
<p>Two main spots: in the API gateway (edge), or as a middleware library in each service. The gateway pattern is more common because it covers everything uniformly. Either way, the actual counting state lives in a shared store so all instances see the same numbers.</p>

<div class="diagram">
<svg viewBox="0 0 800 360" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="800" height="360" fill="transparent"/>
  <text x="400" y="28" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">Distributed Rate Limiter</text>

  <!-- Clients -->
  <g>
    <rect x="40" y="80" width="100" height="36" rx="6" fill="rgba(124,92,255,0.1)" stroke="#7c5cff" stroke-width="1.5"/>
    <text x="90" y="103" text-anchor="middle" fill="#e6e8ee" font-size="12">Client A</text>
    <rect x="40" y="130" width="100" height="36" rx="6" fill="rgba(124,92,255,0.1)" stroke="#7c5cff" stroke-width="1.5"/>
    <text x="90" y="153" text-anchor="middle" fill="#e6e8ee" font-size="12">Client B</text>
    <rect x="40" y="180" width="100" height="36" rx="6" fill="rgba(124,92,255,0.1)" stroke="#7c5cff" stroke-width="1.5"/>
    <text x="90" y="203" text-anchor="middle" fill="#e6e8ee" font-size="12">Client C</text>
  </g>

  <!-- Gateways -->
  <g>
    <rect x="220" y="60" width="140" height="46" rx="8" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="2"/>
    <text x="290" y="88" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">API Gateway 1</text>
    <rect x="220" y="118" width="140" height="46" rx="8" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="2"/>
    <text x="290" y="146" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">API Gateway 2</text>
    <rect x="220" y="176" width="140" height="46" rx="8" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="2"/>
    <text x="290" y="204" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">API Gateway 3</text>
  </g>

  <!-- Redis cluster -->
  <g>
    <rect x="440" y="80" width="180" height="160" rx="10" fill="rgba(239,68,68,0.08)" stroke="#ef4444" stroke-width="2"/>
    <text x="530" y="105" text-anchor="middle" fill="#ef4444" font-size="13" font-weight="700">Redis Cluster</text>
    <text x="530" y="125" text-anchor="middle" fill="#9aa3b2" font-size="11">(sharded by API key)</text>

    <rect x="455" y="140" width="50" height="40" rx="4" fill="rgba(239,68,68,0.15)" stroke="#ef4444"/>
    <text x="480" y="164" text-anchor="middle" fill="#e6e8ee" font-size="11">node 1</text>
    <rect x="510" y="140" width="50" height="40" rx="4" fill="rgba(239,68,68,0.15)" stroke="#ef4444"/>
    <text x="535" y="164" text-anchor="middle" fill="#e6e8ee" font-size="11">node 2</text>
    <rect x="565" y="140" width="50" height="40" rx="4" fill="rgba(239,68,68,0.15)" stroke="#ef4444"/>
    <text x="590" y="164" text-anchor="middle" fill="#e6e8ee" font-size="11">node 3</text>

    <text x="530" y="215" text-anchor="middle" fill="#9aa3b2" font-size="10" font-family="JetBrains Mono">INCR rate:apikey:minute-12345</text>
  </g>

  <!-- Backend -->
  <rect x="680" y="120" width="100" height="80" rx="8" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
  <text x="730" y="155" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Backend</text>
  <text x="730" y="175" text-anchor="middle" fill="#9aa3b2" font-size="11">services</text>

  <!-- Arrows -->
  <path d="M 140 100 L 220 80" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 140 150 L 220 140" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 140 200 L 220 200" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 360 80 L 440 130" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 360 140 L 440 160" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 360 200 L 440 190" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 620 160 L 680 160" stroke="#9aa3b2" stroke-width="2"/>
  <polygon points="680,160 672,156 672,164" fill="#9aa3b2"/>

  <text x="400" y="320" text-anchor="middle" fill="#9aa3b2" font-size="12">Every gateway shares the same Redis state, so limits hold across the fleet</text>
</svg>
</div>

<h2>The algorithm</h2>
<p>Token bucket is the most flexible. Sliding window counter is more accurate for hard limits. Fixed window is simplest. We covered all four in the rate limiting topic. For this design, let's go with sliding window counter using Redis.</p>

<p>Per request, run a Lua script atomically on Redis (Lua scripts in Redis are atomic):</p>
<pre><code>-- KEYS[1] = "rate:apikey:abc"
-- ARGV[1] = current time in seconds
-- ARGV[2] = window size in seconds (60)
-- ARGV[3] = limit (1000)
local count = redis.call('ZCOUNT', KEYS[1], ARGV[1] - ARGV[2], '+inf')
if count >= tonumber(ARGV[3]) then
  return {0, count}  -- denied
end
redis.call('ZADD', KEYS[1], ARGV[1], ARGV[1])
redis.call('EXPIRE', KEYS[1], ARGV[2] * 2)
return {1, count + 1}  -- allowed</code></pre>
<p>This uses a sorted set of timestamps and counts how many are in the current window. Adds the current request's timestamp on success. Sets a TTL to clean up dead keys.</p>

<h2>Sharding Redis</h2>
<p>One Redis instance handles maybe 100K ops per second. For higher throughput, shard by API key. Each gateway hashes the API key and routes to the right shard. Hot keys (one super-active customer) can exceed a single shard's capacity. Solution: split that key across N pseudo-keys and aggregate, accepting slight inaccuracy.</p>

<h2>Failure handling</h2>
<p>What happens if Redis is unreachable? Two strategies. Fail open (allow the request) — easier on users but lets bad actors through. Fail closed (deny the request) — safer but punishes everyone. Most companies fail open with circuit breakers and alarming. Some sensitive endpoints (login, payments) fail closed.</p>

<h2>Approximate limits</h2>
<p>If you can tolerate slight slop, you can dramatically reduce the cost. Each gateway holds a local counter that syncs to Redis every 100 ms. Limits are enforced approximately — a customer might briefly exceed by N gateways' worth of slack, but the average over time is correct. This pattern (approximate counters with periodic reconciliation) scales to insanely high request rates.</p>

<div class="callout">
<strong>Most production rate limiters are slightly inaccurate by design.</strong> Trying to be perfectly exact at scale costs latency and availability that nobody actually wants. Aim for close-enough with safety margins.
</div>
""",
}

TOPICS["design-whatsapp"] = {
    "summary": "Design WhatsApp. Persistent connections at massive scale, message ordering, delivery guarantees, online presence, end-to-end encryption. The classic real-time messaging problem.",
    "keywords": "whatsapp messaging chat e2e encryption websocket xmpp signal protocol",
    "body": """
<h2>The problem</h2>
<p>Build a 1:1 and group messaging service. Messages must be delivered reliably even when recipients are offline. Must support delivery receipts (sent, delivered, read), online presence, group chat up to a few hundred members, and end-to-end encryption.</p>

<h2>Scale numbers</h2>
<p>WhatsApp does roughly 100 billion messages per day. That is 1.2 million messages per second. 2 billion users, with maybe 500 million online concurrently. Handling 500 million simultaneous connections is the central engineering problem.</p>

<h2>The connection layer</h2>
<p>HTTP request/response does not work here. Polling for new messages every few seconds wastes battery and adds latency. The right primitive is a persistent connection — websocket or a custom TCP protocol like WhatsApp's old XMPP variant. Each online user holds an open connection to a "chat server". When a message arrives for them, the server pushes it down that connection.</p>

<p>500 million concurrent connections divided across, say, 50K servers means 10K connections per server. Modern OS and language runtimes can handle this comfortably (Erlang and Go both excel). The user-to-server mapping is in a routing table — when you want to send to user 42, look up which server holds 42's connection, forward there.</p>

<div class="diagram">
<svg viewBox="0 0 800 400" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="800" height="400" fill="transparent"/>
  <text x="400" y="28" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">Messaging System Architecture</text>

  <!-- Sender -->
  <circle cx="80" cy="100" r="22" fill="rgba(124,92,255,0.15)" stroke="#7c5cff" stroke-width="2"/>
  <text x="80" y="105" text-anchor="middle" fill="#e6e8ee" font-size="11">Alice</text>

  <!-- Chat server 1 -->
  <rect x="180" y="70" width="140" height="60" rx="8" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="2"/>
  <text x="250" y="95" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Chat Server 1</text>
  <text x="250" y="115" text-anchor="middle" fill="#9aa3b2" font-size="11">(Alice's connection)</text>

  <!-- Path -->
  <path d="M 102 100 L 180 100" stroke="#22c55e" stroke-width="2"/>
  <polygon points="180,100 172,96 172,104" fill="#22c55e"/>
  <text x="140" y="92" text-anchor="middle" fill="#9aa3b2" font-size="11">websocket</text>

  <!-- Routing -->
  <rect x="380" y="80" width="140" height="50" rx="8" fill="rgba(251,191,36,0.1)" stroke="#fbbf24" stroke-width="2"/>
  <text x="450" y="100" text-anchor="middle" fill="#fbbf24" font-size="13" font-weight="600">Routing Table</text>
  <text x="450" y="120" text-anchor="middle" fill="#9aa3b2" font-size="11">user → server</text>

  <path d="M 320 100 L 380 105" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 520 105 L 580 100" stroke="#9aa3b2" stroke-width="1.5"/>

  <!-- Chat server 2 -->
  <rect x="580" y="70" width="140" height="60" rx="8" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="2"/>
  <text x="650" y="95" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Chat Server 2</text>
  <text x="650" y="115" text-anchor="middle" fill="#9aa3b2" font-size="11">(Bob's connection)</text>

  <!-- Bob -->
  <circle cx="650" cy="180" r="22" fill="rgba(124,92,255,0.15)" stroke="#7c5cff" stroke-width="2"/>
  <text x="650" y="185" text-anchor="middle" fill="#e6e8ee" font-size="11">Bob</text>
  <path d="M 650 130 L 650 158" stroke="#22c55e" stroke-width="2"/>
  <polygon points="650,158 646,150 654,150" fill="#22c55e"/>

  <!-- Persistent storage -->
  <rect x="180" y="240" width="140" height="60" rx="8" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
  <text x="250" y="265" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Message Store</text>
  <text x="250" y="285" text-anchor="middle" fill="#9aa3b2" font-size="11">(undelivered queue)</text>

  <rect x="380" y="240" width="140" height="60" rx="8" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
  <text x="450" y="265" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Push Service</text>
  <text x="450" y="285" text-anchor="middle" fill="#9aa3b2" font-size="11">(APNs / FCM)</text>

  <rect x="580" y="240" width="140" height="60" rx="8" fill="rgba(124,92,255,0.1)" stroke="#7c5cff" stroke-width="2"/>
  <text x="650" y="265" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Presence Service</text>
  <text x="650" y="285" text-anchor="middle" fill="#9aa3b2" font-size="11">(online/last seen)</text>

  <text x="400" y="350" text-anchor="middle" fill="#9aa3b2" font-size="12">If recipient offline → store-and-forward + push notification when next online</text>
</svg>
</div>

<h2>Message flow for a 1:1 chat</h2>
<ol>
<li>Alice sends a message to Chat Server 1 over her websocket.</li>
<li>Server 1 looks up Bob in the routing table. Bob is connected to Server 2.</li>
<li>Server 1 forwards the message to Server 2 over an internal RPC.</li>
<li>Server 2 pushes the message down Bob's websocket.</li>
<li>Bob's app sends an ACK back. Server 1 sends "delivered" status to Alice.</li>
<li>If Bob is offline, the message is stored in the per-user queue and a push notification (APNs/FCM) wakes his phone. When he comes online, the queue is drained.</li>
</ol>

<h2>Message ordering</h2>
<p>Messages within a single conversation must arrive in order. Approach: each conversation has a monotonic sequence number generated by the server. The client displays in sequence-number order, so even if messages arrive out of order due to retries, the UI is correct.</p>

<h2>Group chats</h2>
<p>The naive approach is to fan out the message to N members, doing N delivery operations. This is fine for groups under a few hundred. At Discord/WhatsApp group scale, you batch and parallelize, and may also do server-side fanout where a single message ID is delivered to a group "channel" and members subscribe to it.</p>

<h2>End-to-end encryption</h2>
<p>WhatsApp uses the Signal Protocol. The key property is that the server never sees the message content. Each pair of users has a shared key derived through Diffie-Hellman, and messages are encrypted client-side. The server only sees ciphertext and routing info. This means features like server-side search are impossible without compromising privacy.</p>

<h2>Presence</h2>
<p>Presence (online status, last seen) is high-volume and low-value, so do not over-engineer. Each chat server keeps an in-memory set of which of its connections is "online" and broadcasts changes to friends. Use eventual consistency — if your last-seen is off by a minute, nobody dies.</p>
""",
}

TOPICS["design-youtube"] = {
    "summary": "Design YouTube. Video upload, transcoding, storage at petabyte scale, global delivery via CDN, recommendation, and the surprisingly hard problem of view counting at scale.",
    "keywords": "youtube video streaming transcoding cdn HLS DASH chunked upload recommendations",
    "body": """
<h2>The problem</h2>
<p>Users upload videos. The system transcodes them into multiple resolutions and bitrates. Users worldwide stream them with low buffering. Comments, likes, view counts, recommendations.</p>

<h2>Scale</h2>
<p>500 hours of video uploaded per minute. 1 billion hours watched per day. Petabytes of storage. The dominant cost is bandwidth and storage, not compute.</p>

<h2>Upload pipeline</h2>
<p>Browser uploads via resumable chunked upload (so a dropped connection does not lose the whole file). Raw video lands in object storage (S3 or equivalent). A message goes onto a queue saying "video X needs processing".</p>

<p>A transcoding fleet picks up jobs. For each video, it produces multiple renditions: 144p, 240p, 360p, 480p, 720p, 1080p, sometimes 4K. Each rendition is split into 2-10 second chunks for adaptive streaming (HLS or DASH). Per-rendition manifest plus a master manifest gets generated.</p>

<div class="diagram">
<svg viewBox="0 0 800 380" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="800" height="380" fill="transparent"/>
  <text x="400" y="28" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">Video Pipeline: Upload → Encode → Deliver</text>

  <!-- Upload -->
  <rect x="40" y="70" width="120" height="60" rx="8" fill="rgba(124,92,255,0.1)" stroke="#7c5cff" stroke-width="2"/>
  <text x="100" y="95" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Uploader</text>
  <text x="100" y="115" text-anchor="middle" fill="#9aa3b2" font-size="11">(chunked)</text>

  <!-- Raw storage -->
  <rect x="200" y="70" width="120" height="60" rx="8" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="2"/>
  <text x="260" y="95" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Raw S3</text>
  <text x="260" y="115" text-anchor="middle" fill="#9aa3b2" font-size="11">(original master)</text>

  <!-- Queue -->
  <rect x="360" y="70" width="120" height="60" rx="8" fill="rgba(251,191,36,0.1)" stroke="#fbbf24" stroke-width="2"/>
  <text x="420" y="95" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Job Queue</text>
  <text x="420" y="115" text-anchor="middle" fill="#9aa3b2" font-size="11">(SQS / Kafka)</text>

  <!-- Transcoder fleet -->
  <rect x="520" y="60" width="160" height="80" rx="8" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
  <text x="600" y="85" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Transcoder Fleet</text>
  <text x="600" y="105" text-anchor="middle" fill="#9aa3b2" font-size="11">144p · 360p · 720p</text>
  <text x="600" y="123" text-anchor="middle" fill="#9aa3b2" font-size="11">1080p · 4K · audio</text>

  <!-- Output storage -->
  <rect x="520" y="170" width="160" height="60" rx="8" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="2"/>
  <text x="600" y="195" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Encoded S3</text>
  <text x="600" y="215" text-anchor="middle" fill="#9aa3b2" font-size="11">(HLS/DASH chunks)</text>

  <!-- CDN -->
  <rect x="320" y="270" width="160" height="60" rx="8" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
  <text x="400" y="295" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">CDN</text>
  <text x="400" y="315" text-anchor="middle" fill="#9aa3b2" font-size="11">(global edge cache)</text>

  <!-- Viewers -->
  <circle cx="100" cy="300" r="22" fill="rgba(124,92,255,0.15)" stroke="#7c5cff" stroke-width="2"/>
  <text x="100" y="305" text-anchor="middle" fill="#e6e8ee" font-size="11">Viewer</text>
  <circle cx="700" cy="300" r="22" fill="rgba(124,92,255,0.15)" stroke="#7c5cff" stroke-width="2"/>
  <text x="700" y="305" text-anchor="middle" fill="#e6e8ee" font-size="11">Viewer</text>

  <!-- Arrows -->
  <path d="M 160 100 L 200 100" stroke="#9aa3b2" stroke-width="1.5"/><polygon points="200,100 192,96 192,104" fill="#9aa3b2"/>
  <path d="M 320 100 L 360 100" stroke="#9aa3b2" stroke-width="1.5"/><polygon points="360,100 352,96 352,104" fill="#9aa3b2"/>
  <path d="M 480 100 L 520 100" stroke="#9aa3b2" stroke-width="1.5"/><polygon points="520,100 512,96 512,104" fill="#9aa3b2"/>
  <path d="M 600 140 L 600 170" stroke="#9aa3b2" stroke-width="1.5"/><polygon points="600,170 596,162 604,162" fill="#9aa3b2"/>
  <path d="M 520 200 L 480 280" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 320 300 L 122 300" stroke="#22c55e" stroke-width="2"/><polygon points="122,300 130,296 130,304" fill="#22c55e"/>
  <path d="M 480 300 L 678 300" stroke="#22c55e" stroke-width="2"/><polygon points="678,300 670,296 670,304" fill="#22c55e"/>
</svg>
</div>

<h2>Streaming protocol</h2>
<p>HLS (HTTP Live Streaming) or MPEG-DASH. The video is split into chunks (each maybe 6 seconds). The client downloads a manifest listing all chunks at all qualities. As the player plays, it monitors bandwidth and switches between qualities chunk by chunk. This is "adaptive bitrate streaming" and is why YouTube smoothly degrades quality on slow connections.</p>

<h2>CDN delivery</h2>
<p>You can not serve global users from a single datacenter. Encoded chunks are pushed to a CDN (Cloudflare, Akamai, Google's own). Edge nodes cache popular videos near users. A user in Tokyo hitting a popular video gets it from a Tokyo edge, not from Virginia. This is the difference between 200 ms first frame and 2 seconds first frame.</p>

<h2>Metadata storage</h2>
<p>Video metadata (title, description, uploader, tags, etc.) goes in a relational or document store. Comments are huge volume — stored separately, sharded by video_id. Likes and views are counters with their own scaling problem.</p>

<h2>The view count problem</h2>
<p>A popular video gets 100K views per second. If every view did <code>UPDATE videos SET views = views + 1</code> on a single row, you would have a hot row that would melt the database. Solutions: write events to Kafka instead of incrementing in-line, then have a batch job aggregate counts every few seconds and update the metadata. Or use approximate counters (HyperLogLog). Or per-shard counters that get summed when displayed.</p>

<h2>Recommendations</h2>
<p>Out of scope here, but worth mentioning. A separate ML pipeline ingests watch history, click events, dwell time. Trains models offline. Serves recommendations from an online service. The recommendation feed is heavily personalized and pre-computed for active users.</p>

<h2>Other interesting bits</h2>
<ul>
<li><strong>Live streaming:</strong> Different beast. Uses RTMP for ingest, ultra-low-latency HLS or LL-DASH for playback. End-to-end latency around 5 seconds is the typical target.</li>
<li><strong>Copyright (Content ID):</strong> Fingerprint every uploaded video, match against rights-holder registry, take action. Massive audio/video matching pipeline.</li>
<li><strong>Storage tiering:</strong> Hot videos on fast SSD, long tail on cheaper cold storage. Tiered automatically based on access patterns.</li>
</ul>
""",
}

TOPICS["design-uber"] = {
    "summary": "Design Uber. Real-time location tracking, driver-rider matching, geospatial indexing, surge pricing, ride lifecycle management. The location problem is the fun one.",
    "keywords": "uber lyft ride sharing geospatial geohash quadtree dispatch matching",
    "body": """
<h2>Problem</h2>
<p>Riders open the app and request a ride. The system finds nearby available drivers, picks one, communicates the request. Track both parties on the map in real time. Handle pickup, trip, dropoff, payment.</p>

<h2>Scale</h2>
<p>Tens of millions of rides per day. Millions of drivers online at peak. Drivers report location every 4 seconds while online. That is a write-heavy, geospatial problem.</p>

<h2>Core data model</h2>
<p>Three main entities: User (rider), Driver (with current location), Trip. Trip moves through states: requested → matched → driver arriving → in progress → completed. Each transition is an event.</p>

<h2>Location ingest</h2>
<p>Every driver client sends a location update every 4 seconds via a persistent connection. With 1 million online drivers, that is 250K writes per second of location data. Going to a row-level update on every ping does not scale. Pattern: write to a fast in-memory store (Redis or memcached), with periodic flushes to a persistent store for history.</p>

<h2>Geospatial indexing</h2>
<p>The hard problem: given a rider's location, find all drivers within X kilometers. Two approaches.</p>

<h3>Geohash</h3>
<p>Encode lat/lng into a string where common prefixes mean geographical proximity. Cells are rectangles on the globe. Look up nearby drivers by querying for nearby geohash prefixes. Simple, but cells distort near the poles, and edge cases happen at cell boundaries.</p>

<h3>Quadtree / S2 cells</h3>
<p>Recursively divide space into cells, four at a time, until each cell has roughly the same number of drivers. Google's S2 library is the gold standard. Uber actually uses a variant called H3 (hexagonal cells) which has nicer properties for movement.</p>

<div class="diagram">
<svg viewBox="0 0 760 360" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="760" height="360" fill="transparent"/>
  <text x="380" y="28" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">Geospatial Driver Lookup (H3 hexes)</text>

  <!-- Hex grid - simplified -->
  <g stroke="#3a3f4b" stroke-width="1" fill="none">
    <polygon points="200,100 240,80 280,100 280,140 240,160 200,140"/>
    <polygon points="280,100 320,80 360,100 360,140 320,160 280,140"/>
    <polygon points="360,100 400,80 440,100 440,140 400,160 360,140"/>
    <polygon points="440,100 480,80 520,100 520,140 480,160 440,140"/>
    <polygon points="240,160 280,140 320,160 320,200 280,220 240,200"/>
    <polygon points="320,160 360,140 400,160 400,200 360,220 320,200"/>
    <polygon points="400,160 440,140 480,160 480,200 440,220 400,200"/>
    <polygon points="200,220 240,200 280,220 280,260 240,280 200,260"/>
    <polygon points="280,220 320,200 360,220 360,260 320,280 280,260"/>
    <polygon points="360,220 400,200 440,220 440,260 400,280 360,260"/>
    <polygon points="440,220 480,200 520,220 520,260 480,280 440,260"/>
  </g>

  <!-- Highlight rider's hex and neighbors -->
  <polygon points="320,160 360,140 400,160 400,200 360,220 320,200" fill="rgba(34,197,94,0.2)" stroke="#22c55e" stroke-width="2"/>
  <polygon points="240,160 280,140 320,160 320,200 280,220 240,200" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="1.5"/>
  <polygon points="400,160 440,140 480,160 480,200 440,220 400,200" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="1.5"/>
  <polygon points="280,100 320,80 360,100 360,140 320,160 280,140" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="1.5"/>
  <polygon points="360,100 400,80 440,100 440,140 400,160 360,140" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="1.5"/>
  <polygon points="280,220 320,200 360,220 360,260 320,280 280,260" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="1.5"/>
  <polygon points="360,220 400,200 440,220 440,260 400,280 360,260" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="1.5"/>

  <!-- Rider -->
  <circle cx="360" cy="180" r="6" fill="#7c5cff"/>
  <text x="360" y="170" text-anchor="middle" fill="#7c5cff" font-size="11" font-weight="600">Rider</text>

  <!-- Drivers as dots -->
  <g fill="#22d3ee">
    <circle cx="270" cy="180" r="4"/>
    <circle cx="290" cy="200" r="4"/>
    <circle cx="420" cy="195" r="4"/>
    <circle cx="380" cy="240" r="4"/>
    <circle cx="340" cy="120" r="4"/>
    <circle cx="320" cy="240" r="4"/>
    <circle cx="450" cy="180" r="4"/>
  </g>

  <!-- Far away drivers (not queried) -->
  <g fill="#6b7280">
    <circle cx="220" cy="120" r="4"/>
    <circle cx="500" cy="240" r="4"/>
  </g>

  <text x="380" y="330" text-anchor="middle" fill="#9aa3b2" font-size="12">Query rider's hex + 6 neighbors. Skip the rest. Hundreds of drivers reduced to a few.</text>
</svg>
</div>

<h2>Matching</h2>
<p>When a rider requests a ride, the system queries the local hex (and a few neighboring hexes) for available drivers. Filter by ride type, vehicle availability, ETA. Pick the best match — usually closest by ETA, sometimes optimized for global efficiency (drivers in low-density areas may get priority to keep coverage).</p>

<p>The matching service then sends the offer to the driver. They have, say, 15 seconds to accept. If declined or timed out, try the next best driver. This is a synchronous workflow with timeouts and rebid logic.</p>

<h2>Trip lifecycle</h2>
<p>Once matched, both parties are notified. Their locations stream in real time and the app shows the driver moving on the map. State transitions are recorded as events. Events drive payments, ratings, and analytics downstream.</p>

<h2>Surge pricing</h2>
<p>A pricing service watches local supply (drivers in hex) vs demand (active requests in hex). When demand outstrips supply, multiplier goes up. Updates every 30 seconds or so. Per-hex granularity gives geographically meaningful surge zones. The model is more complex in production (predicts future demand, smooths transitions) but the core idea is just a ratio.</p>

<h2>Things to call out</h2>
<ul>
<li><strong>Cancellations:</strong> Riders or drivers can cancel up to a point. State machine carefully designed so cancellations during transit do not leave the system inconsistent.</li>
<li><strong>Failures during a trip:</strong> If the driver's app crashes mid-trip, location stops. App reconnect resumes from last state. Trip ends are persisted server-side.</li>
<li><strong>Multi-region:</strong> A rider in NYC does not need data from a driver in LA. Partition the system geographically, reducing the global state to a manageable size per region.</li>
</ul>
""",
}

TOPICS["design-notification-system"] = {
    "summary": "Design a system that sends push, email, SMS, and in-app notifications at scale. The challenge is reliable delivery across multiple channels with personalization, scheduling, and aggressive rate control.",
    "keywords": "notification push notification APNs FCM email SMS notification fanout deduplication",
    "body": """
<h2>Problem</h2>
<p>Build a service that lets other services in the company say "send a notification to user X about event Y" and reliably delivers it via the right channels (push, email, SMS, in-app). Handle billions of notifications per day. Respect user preferences. Avoid spam and duplicates.</p>

<h2>Why this is hard</h2>
<p>Each channel has its own provider with its own quirks. APNs for iOS push, FCM for Android, SES or SendGrid for email, Twilio for SMS. Each has rate limits, errors, retry semantics. Each has different delivery guarantees. Users have preferences across channels and topics. Some notifications are urgent, some can be batched. And the volume is huge.</p>

<h2>Architecture</h2>

<div class="diagram">
<svg viewBox="0 0 800 400" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="800" height="400" fill="transparent"/>
  <text x="400" y="28" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">Notification System</text>

  <!-- Producer services -->
  <rect x="40" y="70" width="120" height="36" rx="6" fill="rgba(124,92,255,0.1)" stroke="#7c5cff" stroke-width="1.5"/>
  <text x="100" y="93" text-anchor="middle" fill="#e6e8ee" font-size="12">Order Service</text>
  <rect x="40" y="120" width="120" height="36" rx="6" fill="rgba(124,92,255,0.1)" stroke="#7c5cff" stroke-width="1.5"/>
  <text x="100" y="143" text-anchor="middle" fill="#e6e8ee" font-size="12">Auth Service</text>
  <rect x="40" y="170" width="120" height="36" rx="6" fill="rgba(124,92,255,0.1)" stroke="#7c5cff" stroke-width="1.5"/>
  <text x="100" y="193" text-anchor="middle" fill="#e6e8ee" font-size="12">Marketing</text>

  <!-- Notification API -->
  <rect x="200" y="100" width="140" height="80" rx="8" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="2"/>
  <text x="270" y="130" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Notification API</text>
  <text x="270" y="150" text-anchor="middle" fill="#9aa3b2" font-size="11">+ template engine</text>
  <text x="270" y="168" text-anchor="middle" fill="#9aa3b2" font-size="11">+ user prefs lookup</text>

  <!-- Queue -->
  <rect x="380" y="100" width="140" height="80" rx="8" fill="rgba(251,191,36,0.1)" stroke="#fbbf24" stroke-width="2"/>
  <text x="450" y="130" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Per-channel queues</text>
  <text x="450" y="150" text-anchor="middle" fill="#9aa3b2" font-size="11">push / email / sms</text>
  <text x="450" y="168" text-anchor="middle" fill="#9aa3b2" font-size="11">priority lanes</text>

  <!-- Channel workers -->
  <rect x="560" y="60" width="160" height="36" rx="6" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="1.5"/>
  <text x="640" y="83" text-anchor="middle" fill="#e6e8ee" font-size="12">Push worker → APNs/FCM</text>
  <rect x="560" y="110" width="160" height="36" rx="6" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="1.5"/>
  <text x="640" y="133" text-anchor="middle" fill="#e6e8ee" font-size="12">Email worker → SES</text>
  <rect x="560" y="160" width="160" height="36" rx="6" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="1.5"/>
  <text x="640" y="183" text-anchor="middle" fill="#e6e8ee" font-size="12">SMS worker → Twilio</text>
  <rect x="560" y="210" width="160" height="36" rx="6" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="1.5"/>
  <text x="640" y="233" text-anchor="middle" fill="#e6e8ee" font-size="12">In-app worker → WS</text>

  <!-- User prefs DB -->
  <rect x="200" y="230" width="140" height="50" rx="8" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
  <text x="270" y="252" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">User Prefs</text>
  <text x="270" y="270" text-anchor="middle" fill="#9aa3b2" font-size="11">channels · topics · DND</text>

  <!-- Dedupe -->
  <rect x="380" y="230" width="140" height="50" rx="8" fill="rgba(239,68,68,0.1)" stroke="#ef4444" stroke-width="2"/>
  <text x="450" y="252" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Dedupe Cache</text>
  <text x="450" y="270" text-anchor="middle" fill="#9aa3b2" font-size="11">recent notification IDs</text>

  <!-- Tracking -->
  <rect x="560" y="280" width="160" height="50" rx="8" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="2"/>
  <text x="640" y="302" text-anchor="middle" fill="#e6e8ee" font-size="13" font-weight="600">Delivery Tracking</text>
  <text x="640" y="320" text-anchor="middle" fill="#9aa3b2" font-size="11">opens · clicks · bounces</text>

  <!-- Arrows -->
  <path d="M 160 90 L 200 130" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 160 138 L 200 145" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 160 188 L 200 160" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 340 140 L 380 140" stroke="#9aa3b2" stroke-width="2"/><polygon points="380,140 372,136 372,144" fill="#9aa3b2"/>
  <path d="M 520 130 L 560 80" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 520 140 L 560 130" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 520 150 L 560 180" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 520 160 L 560 230" stroke="#9aa3b2" stroke-width="1.5"/>
  <path d="M 270 180 L 270 230" stroke="#9aa3b2" stroke-width="1.5" stroke-dasharray="3,3"/>
  <path d="M 450 180 L 450 230" stroke="#9aa3b2" stroke-width="1.5" stroke-dasharray="3,3"/>
</svg>
</div>

<h2>The flow</h2>
<ol>
<li>Producer service POSTs to Notification API: <code>{user_id, type: "order_shipped", data: {...}}</code></li>
<li>API loads user preferences. If they have opted out of marketing emails or are in Do Not Disturb hours, drop or defer that channel.</li>
<li>API renders the message from a template (per channel, per locale).</li>
<li>Dedupe check: have we sent this exact notification (same key) recently? If yes, skip.</li>
<li>API enqueues one job per channel into the appropriate queue.</li>
<li>Channel workers consume jobs, call the provider API, handle errors.</li>
<li>Delivery status (sent, delivered, opened, bounced) is tracked back via webhooks for analytics.</li>
</ol>

<h2>Channel-specific gotchas</h2>
<ul>
<li><strong>APNs/FCM:</strong> Token expires when user reinstalls. Worker must handle "invalid token" by marking the device dead in your DB. Provider has rate limits per app, plan accordingly.</li>
<li><strong>Email:</strong> Bounce handling is critical. Hard bounces should suppress the address forever. Soft bounces retry. Sender reputation depends on it.</li>
<li><strong>SMS:</strong> Expensive ($0.01-$0.10 per message). Heavily rate-limit and reserve for high-value notifications. Comply with regulations (TCPA in US, GDPR in EU). Honor STOP responses.</li>
<li><strong>In-app:</strong> If the user is online, push down their websocket. If offline, store in a notifications inbox they see when they next open the app.</li>
</ul>

<h2>Reliability</h2>
<p>Notifications are at-least-once by default. Idempotency key (the notification ID) ensures retries do not double-send. Failed sends go to a dead-letter queue for manual investigation. Critical channels (auth codes, payment confirmations) have higher priority queues with SLAs.</p>

<h2>Throttling and aggregation</h2>
<p>If a user has 50 events in 5 minutes, do not send 50 push notifications. Aggregate: "You have 50 new likes". The aggregation logic is per notification type. Some are time-windowed, some are count-windowed, some are user-controlled in their preferences.</p>

<div class="callout">
<strong>Operational lesson:</strong> Your notification system will eventually be used to spam users. Build admin tools that can pause specific notification types globally, mute marketing across the system, or rate-limit by event source. The day a bug sends 50 notifications to every user is the day you need that switch.
</div>
""",
}
