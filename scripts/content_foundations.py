TOPICS = {}

TOPICS["what-is-system-design"] = {
    "summary": "System design is the craft of choosing the right pieces and gluing them together so a software product survives traffic, failure, and time. It is less about writing code and more about making decisions you can defend two years later.",
    "keywords": "introduction architecture overview basics",
    "body": """
<h2>So what is system design, really?</h2>
<p>Picture this. You wrote a clean little app over the weekend. Maybe a URL shortener. It works on your laptop. You deploy it. Ten people use it. Smooth. Now your friend tweets about it and overnight it has fifty thousand users. Your single server starts melting. The database is on fire. Half the requests time out. Your laptop finally crashes when you try to ssh in.</p>
<p>Welcome to system design. The discipline starts the moment "it works on my machine" stops being enough.</p>
<p>System design is the practice of structuring software so it can handle real-world load, failure, and change. We are not talking about which framework to use or how to indent your braces. We are talking about questions like: where does the data live? What happens when one server dies? How do we add a feature without breaking the existing ones? How do we keep the lights on at 3 AM when something inevitably goes wrong?</p>

<h2>Why bother learning it?</h2>
<p>Three honest reasons.</p>
<p><strong>One, your career.</strong> Mid and senior engineering interviews almost always include a system design round. Not because the interviewer cares about your knowledge of Kafka, but because they want to know if you can reason about trade-offs out loud. You will not get the senior title without this skill.</p>
<p><strong>Two, the bugs you do not want.</strong> The worst production bugs are not syntax errors. They are subtle race conditions, cascading failures, data inconsistencies between services. These all come from architectural choices made (or not made) months earlier. Good system design prevents entire categories of bugs from ever existing.</p>
<p><strong>Three, talking to other engineers.</strong> Once you understand the vocabulary (consistent hashing, idempotency, eventual consistency, circuit breakers), you can read any architecture diagram and contribute to any technical discussion. Without it, you nod along while pretending to follow.</p>

<div class="diagram">
<svg viewBox="0 0 700 320" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="g1" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#7c5cff"/>
      <stop offset="1" stop-color="#22d3ee"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="700" height="320" fill="transparent"/>

  <!-- Client side -->
  <text x="60" y="30" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12" font-weight="600">USERS</text>
  <circle cx="80" cy="80" r="22" fill="none" stroke="#7c5cff" stroke-width="2"/>
  <circle cx="80" cy="140" r="22" fill="none" stroke="#7c5cff" stroke-width="2"/>
  <circle cx="80" cy="200" r="22" fill="none" stroke="#7c5cff" stroke-width="2"/>
  <text x="80" y="245" fill="#6b7280" font-family="Inter,sans-serif" font-size="11" text-anchor="middle">millions</text>

  <!-- Edge -->
  <text x="200" y="30" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12" font-weight="600">EDGE</text>
  <rect x="170" y="60" width="100" height="48" rx="8" fill="#161a23" stroke="#2a3142"/>
  <text x="220" y="88" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13" text-anchor="middle">CDN</text>
  <rect x="170" y="130" width="100" height="48" rx="8" fill="#161a23" stroke="#2a3142"/>
  <text x="220" y="158" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13" text-anchor="middle">Load Balancer</text>

  <!-- App layer -->
  <text x="360" y="30" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12" font-weight="600">APP TIER</text>
  <rect x="330" y="60" width="100" height="38" rx="6" fill="#11141b" stroke="url(#g1)" stroke-width="1.5"/>
  <text x="380" y="83" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="12" text-anchor="middle">API server</text>
  <rect x="330" y="110" width="100" height="38" rx="6" fill="#11141b" stroke="url(#g1)" stroke-width="1.5"/>
  <text x="380" y="133" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="12" text-anchor="middle">API server</text>
  <rect x="330" y="160" width="100" height="38" rx="6" fill="#11141b" stroke="url(#g1)" stroke-width="1.5"/>
  <text x="380" y="183" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="12" text-anchor="middle">API server</text>

  <!-- Cache and queue -->
  <text x="510" y="30" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12" font-weight="600">CACHE / ASYNC</text>
  <rect x="490" y="60" width="100" height="38" rx="6" fill="#161a23" stroke="#34d399"/>
  <text x="540" y="83" fill="#34d399" font-family="Inter,sans-serif" font-size="12" text-anchor="middle">Cache</text>
  <rect x="490" y="110" width="100" height="38" rx="6" fill="#161a23" stroke="#fbbf24"/>
  <text x="540" y="133" fill="#fbbf24" font-family="Inter,sans-serif" font-size="12" text-anchor="middle">Queue</text>

  <!-- Storage -->
  <text x="510" y="200" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12" font-weight="600">STORAGE</text>
  <ellipse cx="540" cy="240" rx="50" ry="14" fill="none" stroke="#7c5cff" stroke-width="1.5"/>
  <line x1="490" y1="240" x2="490" y2="270" stroke="#7c5cff" stroke-width="1.5"/>
  <line x1="590" y1="240" x2="590" y2="270" stroke="#7c5cff" stroke-width="1.5"/>
  <ellipse cx="540" cy="270" rx="50" ry="14" fill="none" stroke="#7c5cff" stroke-width="1.5"/>
  <text x="540" y="293" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11" text-anchor="middle">Database</text>

  <!-- arrows -->
  <line x1="105" y1="80" x2="165" y2="80" stroke="#6b7280" stroke-width="1.5"/>
  <line x1="105" y1="140" x2="165" y2="140" stroke="#6b7280" stroke-width="1.5"/>
  <line x1="105" y1="200" x2="165" y2="155" stroke="#6b7280" stroke-width="1.5"/>
  <line x1="270" y1="155" x2="328" y2="130" stroke="#6b7280" stroke-width="1.5"/>
  <line x1="430" y1="80" x2="488" y2="80" stroke="#6b7280" stroke-width="1.5"/>
  <line x1="430" y1="130" x2="488" y2="130" stroke="#6b7280" stroke-width="1.5"/>
  <line x1="430" y1="180" x2="490" y2="240" stroke="#6b7280" stroke-width="1.5"/>
</svg>
<div class="caption">A typical web system: users hit an edge layer that fans out to a horizontal app tier, which talks to caches, queues, and a database.</div>
</div>

<h2>The five concerns every system has</h2>
<p>Every system, no matter how simple or complex, must answer five questions. If you can answer these confidently for your design, you have done good work.</p>

<h3>1. Scalability</h3>
<p>Can the system handle ten times the traffic? A hundred times? You do this by adding more machines (horizontal) or bigger machines (vertical). Real systems do both, but lean heavily on horizontal because there is no biggest machine. We will spend a whole chapter on this.</p>

<h3>2. Availability</h3>
<p>If a server, a region, or a database goes down, does the user notice? Availability is measured in nines. Three nines (99.9%) is about 9 hours of downtime a year. Five nines (99.999%) is about 5 minutes. Each extra nine costs roughly ten times more to engineer.</p>

<h3>3. Consistency</h3>
<p>If I update my profile photo, does my friend see the new one immediately? Or could they see the old one for ten seconds? In a single-machine app, consistency is free. The moment you have two replicas of any data, consistency becomes a deliberate choice with trade-offs.</p>

<h3>4. Latency</h3>
<p>How long between a user pressing a button and seeing a response? Anything over 100ms feels sluggish to a human. Anything over 1 second feels broken. Latency is dictated by speed of light (you can not go faster than 30ms across the planet), distance, and how many hops your request makes inside your system.</p>

<h3>5. Cost</h3>
<p>The least sexy concern, the one most often forgotten. Every architectural choice has a bill. A microservice that handles 100 requests a second on its own dedicated cluster is technically beautiful and financially absurd.</p>

<div class="callout tip">
<strong>The senior architect mindset</strong>
You will rarely optimize all five at once. They trade off against each other. CAP theorem (which we cover later) says you literally cannot have perfect consistency and perfect availability in a partition. The job is to know which two or three matter most for the product you are building, and consciously sacrifice the others.
</div>

<h2>How a system design conversation actually goes</h2>
<p>If you watch a senior engineer work through a design problem (and you should, often), you will see a repeating loop:</p>
<ol>
<li><strong>Clarify the requirements.</strong> What does the system actually need to do? What does it not need to do? What is the scale we are designing for?</li>
<li><strong>Estimate the load.</strong> Numbers. Reads per second, writes per second, total storage in 5 years. Without numbers, every design is reasonable.</li>
<li><strong>Sketch the high-level pieces.</strong> Boxes and arrows. Client, API, database, cache, queue. Ugly is fine.</li>
<li><strong>Walk through one user flow end to end.</strong> Pick the most common operation. Show how it goes through every box.</li>
<li><strong>Identify the bottlenecks.</strong> Where will it break first? The database? A single service? A network hop?</li>
<li><strong>Apply patterns to fix the bottlenecks.</strong> Cache, shard, replicate, queue, batch. Each pattern has a cost.</li>
<li><strong>Discuss what you would not do.</strong> The things you considered and rejected, with reasoning.</li>
</ol>
<p>Notice what is not on this list. Picking a programming language. Choosing AWS over GCP. Drawing a perfect UML diagram. Those are details. They come later, if at all.</p>

<h2>How to use this guide</h2>
<p>The chapters are ordered. Each one builds on the previous. If you are starting from scratch, read in order. If you have a specific topic you need, jump straight to it; we cross-reference everything.</p>
<p>Each topic ends with a real-world example, the trade-offs, and what you should walk away knowing. The case studies chapter is where everything comes together. By the time you have worked through the WhatsApp design, you will have used almost every concept in the book.</p>
<p>One more thing. System design is not memorization. Two architects given the same problem will draw different diagrams and both can be right. What matters is whether you can defend your choices when someone pushes back. That is what we are training here. Let's go.</p>
"""
}

TOPICS["functional-non-functional-requirements"] = {
    "summary": "Functional requirements describe what the system does. Non-functional requirements describe how well it does it. Confusing the two is the most common rookie mistake in system design.",
    "keywords": "requirements gathering NFR FR scoping",
    "body": """
<h2>The split that decides everything</h2>
<p>Before you draw a single box, before you pick a single technology, you need to know two things: what the system has to do, and how well it has to do it. The first is functional requirements. The second is non-functional. Get these clear and the design follows. Get them muddled and you will build the wrong thing well, or the right thing badly.</p>

<h2>Functional requirements (FR)</h2>
<p>These are the user-visible features. Things you could write as a sentence ending in a verb the user performs.</p>
<p>For a URL shortener, the functional requirements look like:</p>
<ul>
<li>Users can submit a long URL and get back a short URL.</li>
<li>Visiting the short URL redirects to the long URL.</li>
<li>Users can see the click count for their links.</li>
<li>Users can set a custom alias.</li>
</ul>
<p>That's it. Notice none of these say anything about how fast, how scalable, or how secure. They just describe behavior.</p>

<h2>Non-functional requirements (NFR)</h2>
<p>These describe the qualities the system must have while doing the functional things. They are the constraints that make architecture necessary.</p>
<p>For the same URL shortener:</p>
<ul>
<li>The system must serve 100 million redirects per day.</li>
<li>Redirects should resolve in under 100ms at the 99th percentile.</li>
<li>The service should be available 99.99% of the time.</li>
<li>Short URLs must never collide.</li>
<li>Click counts can be a few seconds stale; that's acceptable.</li>
</ul>
<p>This is where architecture lives. The functional requirement says "redirect a URL". The non-functional requirement says "do it 100 million times a day, in under 100ms, with four nines of uptime, while keeping the IDs unique". Those NFRs are why you need a cache, a CDN, a distributed ID generator, and replication.</p>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="700" height="280" fill="transparent"/>

  <rect x="40" y="30" width="290" height="220" rx="12" fill="#11141b" stroke="#7c5cff" stroke-width="1.5"/>
  <text x="185" y="60" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="14" font-weight="700">FUNCTIONAL</text>
  <text x="185" y="78" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">What the system does</text>
  <text x="60" y="110" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">→ User signs up</text>
  <text x="60" y="135" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">→ User posts a tweet</text>
  <text x="60" y="160" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">→ User follows another user</text>
  <text x="60" y="185" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">→ Feed shows recent posts</text>
  <text x="60" y="210" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">→ User likes a post</text>
  <text x="60" y="235" fill="#6b7280" font-family="Inter,sans-serif" font-size="12" font-style="italic">Verbs. Actions. Features.</text>

  <rect x="370" y="30" width="290" height="220" rx="12" fill="#11141b" stroke="#22d3ee" stroke-width="1.5"/>
  <text x="515" y="60" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">NON-FUNCTIONAL</text>
  <text x="515" y="78" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">How well it does it</text>
  <text x="390" y="110" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">→ 100K writes/sec peak</text>
  <text x="390" y="135" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">→ p99 latency &lt; 200ms</text>
  <text x="390" y="160" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">→ 99.99% availability</text>
  <text x="390" y="185" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">→ Eventual consistency OK</text>
  <text x="390" y="210" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">→ Data retained 7 years</text>
  <text x="390" y="235" fill="#6b7280" font-family="Inter,sans-serif" font-size="12" font-style="italic">Numbers. Constraints. Guarantees.</text>
</svg>
<div class="caption">Functional requirements describe behavior. Non-functional requirements describe the qualities that behavior must have.</div>
</div>

<h2>The categories of NFRs you actually need to ask about</h2>
<p>In an interview or design review, walk through this checklist. You will not need every one for every system, but you should know which apply.</p>
<table>
<tr><th>Category</th><th>Example question</th></tr>
<tr><td>Scale</td><td>Daily active users? Peak QPS? Storage growth per year?</td></tr>
<tr><td>Latency</td><td>p50, p95, p99 targets for each user-facing flow?</td></tr>
<tr><td>Availability</td><td>How many nines? Is downtime measured per region?</td></tr>
<tr><td>Consistency</td><td>Strong, eventual, or read-your-writes? Per operation?</td></tr>
<tr><td>Durability</td><td>Can we lose any data on a crash? Within how many seconds?</td></tr>
<tr><td>Security</td><td>Auth, encryption at rest and in transit, audit logging?</td></tr>
<tr><td>Compliance</td><td>GDPR, HIPAA, PCI? Data residency requirements?</td></tr>
<tr><td>Cost</td><td>Budget envelope? Cost per user limit?</td></tr>
</table>

<h2>The hidden requirements nobody mentions</h2>
<p>Here is what separates seniors from juniors. Seniors ask about the requirements no one wrote down.</p>
<p><strong>Operational requirements.</strong> Who runs this at 3 AM? How does on-call see what's wrong? Can we deploy without downtime? Can we roll back in 5 minutes? If the answer to any of these is "we'll figure it out later", later costs ten times more than now.</p>
<p><strong>Evolution requirements.</strong> What features will likely be added in the next year? Designing for "we will never need that" is how monoliths become unmaintainable. Designing for every imaginable future is how you build a configuration server when you needed a CRUD app. Aim for the middle.</p>
<p><strong>Failure requirements.</strong> What happens when (not if) the database goes down? When the network partitions? When a downstream API returns 500s for an hour? "It throws an exception" is not an answer.</p>

<h2>How to gather requirements in a real meeting</h2>
<p>The product manager almost never gives you NFRs. They give you FRs and assume the system "just works fast". You have to extract NFRs by asking. Three questions usually unlock the conversation:</p>
<ol>
<li><strong>How many users do you expect in year one?</strong> This anchors scale.</li>
<li><strong>What is unacceptable downtime for the business?</strong> This anchors availability.</li>
<li><strong>Which feature is the most painful for the user if it is slow?</strong> This anchors latency priorities.</li>
</ol>
<p>From those three answers you can usually back into all the other NFRs.</p>

<div class="callout warn">
<strong>The most common requirements mistake</strong>
Treating "make it scalable" as a requirement. It is not. It is a hand-wave. The real requirement is a number: 10K QPS, 100K QPS, or 10M QPS? Each tier needs a fundamentally different architecture. Without the number, every design is correct and useless.
</div>

<h2>Walking through a real example</h2>
<p>Imagine your PM says: "We need to build a comment system for our blog."</p>
<p>A junior engineer hears that and starts thinking about MongoDB schemas.</p>
<p>A senior engineer asks:</p>
<ul>
<li>How many comments per post on average? Top of distribution?</li>
<li>How fast does a new comment need to appear for the author? For other readers?</li>
<li>Do we need threaded replies? How deep?</li>
<li>Do we moderate before or after publishing?</li>
<li>What happens to comments if a post is deleted?</li>
<li>Do users need to edit or delete their own comments?</li>
<li>How long do we retain comment data?</li>
<li>Are there legal requirements (CSAM scanning, takedown requests)?</li>
</ul>
<p>Now you have an actual specification. Half the questions reveal product decisions the PM had not even thought about. That is the value of this step. You are not just designing a system, you are designing the conversation that produces the system.</p>

<h2>Walk-away rules</h2>
<p>Before you build anything, force yourself to write FRs and NFRs separately. Two columns on a page. If a "requirement" can fit in either column, it is too vague to be useful. Sharpen it until it lands clearly in one. Only then do you start drawing boxes.</p>
"""
}

TOPICS["back-of-envelope-estimation"] = {
    "summary": "Back-of-the-envelope numbers turn vague requirements into concrete designs. You learn six rules of thumb, do quick math, and suddenly know whether you need one server or a thousand.",
    "keywords": "estimation napkin math QPS storage capacity planning",
    "body": """
<h2>Why architects do napkin math</h2>
<p>"It depends" is the most useless phrase in system design. So is "a lot of users". The job of estimation is to convert vague phrases into numbers, because numbers force decisions. Once you can say "10K writes per second, growing 2x a year, 1KB per write", you can compute everything else: storage, bandwidth, server count, cache size. The estimation is rough on purpose. We are not trying to be precise, we are trying to be approximately right.</p>
<p>If your estimate is off by 2x, you will probably still build the right thing. If it is off by 100x, you will build the wrong thing. The whole point is to make sure you are in the right order of magnitude.</p>

<h2>The numbers every engineer should know</h2>
<p>Memorize these. They show up in every estimation problem.</p>

<h3>Powers of 2 (storage)</h3>
<table>
<tr><th>Suffix</th><th>Value</th><th>What it represents</th></tr>
<tr><td>KB</td><td>10³ ≈ 2¹⁰</td><td>1,000 bytes (a paragraph of text)</td></tr>
<tr><td>MB</td><td>10⁶ ≈ 2²⁰</td><td>1 million bytes (a small image)</td></tr>
<tr><td>GB</td><td>10⁹ ≈ 2³⁰</td><td>1 billion bytes (a movie)</td></tr>
<tr><td>TB</td><td>10¹²</td><td>1,000 GB</td></tr>
<tr><td>PB</td><td>10¹⁵</td><td>1,000 TB</td></tr>
</table>

<h3>Latency numbers (Jeff Dean's classic list, simplified)</h3>
<table>
<tr><th>Operation</th><th>Time</th></tr>
<tr><td>L1 cache reference</td><td>0.5 ns</td></tr>
<tr><td>L2 cache reference</td><td>7 ns</td></tr>
<tr><td>Main memory reference</td><td>100 ns</td></tr>
<tr><td>Read 1 MB from memory</td><td>250 µs</td></tr>
<tr><td>SSD random read</td><td>150 µs</td></tr>
<tr><td>Round trip in same datacenter</td><td>500 µs</td></tr>
<tr><td>Read 1 MB from SSD</td><td>1 ms</td></tr>
<tr><td>HDD seek</td><td>10 ms</td></tr>
<tr><td>Round trip across continents</td><td>150 ms</td></tr>
</table>
<p>The headline insight: memory is 100x faster than SSD, SSD is 100x faster than disk seek, and a round trip across the world is 100x slower than a round trip in the datacenter. Caching exists because of these gaps.</p>

<h3>Time math</h3>
<p>Seconds in a day: 86,400. Round to <strong>100K</strong>. Seconds in a month: ~2.5 million. Seconds in a year: ~30 million. These three numbers will save you ten minutes of math in every estimation problem.</p>

<h2>The estimation recipe</h2>
<p>Given a system, follow these five steps in order.</p>
<ol>
<li><strong>Estimate users.</strong> Daily active users (DAU). Often given. If not, derive from monthly active users assuming DAU ≈ 30% of MAU.</li>
<li><strong>Estimate per-user activity.</strong> How many reads and writes does a user make per day? Be specific by feature.</li>
<li><strong>Convert to QPS.</strong> Total daily ops divided by 100K seconds. Multiply by 2-3 for peak.</li>
<li><strong>Estimate storage.</strong> Per-write size × writes per day × retention period.</li>
<li><strong>Estimate bandwidth.</strong> Per-read size × reads per second.</li>
</ol>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="700" height="280" fill="transparent"/>
  <text x="350" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">ESTIMATION FUNNEL</text>

  <rect x="240" y="50" width="220" height="40" rx="8" fill="#11141b" stroke="#7c5cff"/>
  <text x="350" y="75" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">DAU (e.g. 100M)</text>

  <rect x="220" y="105" width="260" height="40" rx="8" fill="#11141b" stroke="#7c5cff"/>
  <text x="350" y="130" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">× actions/user/day (e.g. 5 tweets)</text>

  <rect x="200" y="160" width="300" height="40" rx="8" fill="#11141b" stroke="#22d3ee"/>
  <text x="350" y="185" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">÷ 100K seconds = 5K writes/sec</text>

  <rect x="180" y="215" width="340" height="40" rx="8" fill="#11141b" stroke="#34d399"/>
  <text x="350" y="240" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">× peak factor 2-3 = 10-15K writes/sec peak</text>

  <line x1="350" y1="90" x2="350" y2="105" stroke="#6b7280"/>
  <line x1="350" y1="145" x2="350" y2="160" stroke="#6b7280"/>
  <line x1="350" y1="200" x2="350" y2="215" stroke="#6b7280"/>
</svg>
<div class="caption">From DAU to peak QPS in four steps. Each step you make a clear assumption that anyone can challenge.</div>
</div>

<h2>Worked example: Twitter-like service</h2>
<p>Let's design for 200M DAU. The PM tells you the average user posts 2 tweets a day and reads 200 tweets a day. Ready?</p>

<h3>Writes per second</h3>
<p>200M users × 2 tweets = 400M tweets/day. Divide by 100K seconds = <strong>4,000 writes/sec average</strong>. Peak is roughly 3x → <strong>12K writes/sec peak</strong>.</p>

<h3>Reads per second</h3>
<p>200M users × 200 tweet reads = 40 billion reads/day. Divide by 100K = <strong>400K reads/sec average</strong>. Peak ~ <strong>1.2M reads/sec</strong>.</p>
<p>Read to write ratio is 100:1. That tells you immediately you need to optimize hard for reads. Caching becomes mandatory, not optional.</p>

<h3>Storage</h3>
<p>Each tweet ~ 300 bytes (text) + 100 bytes (metadata). Round to 500 bytes. With media references: ~1 KB. Daily writes: 400M × 1 KB = <strong>400 GB/day</strong>. Yearly: ~150 TB. With 3x replication: ~450 TB/year. Over 5 years: ~2 PB.</p>

<h3>Bandwidth</h3>
<p>Reads: 400K/sec × 1 KB = <strong>400 MB/sec read bandwidth</strong>. That's just text. Add images and the number can 10x or 100x.</p>

<p>From those four lines of math, you now know:</p>
<ul>
<li>You need a horizontally scaled write tier (12K/sec is too much for one DB).</li>
<li>You need aggressive read caching (1.2M reads/sec).</li>
<li>You need sharded storage (PB-scale data).</li>
<li>You need a CDN (high read bandwidth).</li>
</ul>
<p>Five minutes of math gave you the entire architectural skeleton.</p>

<div class="simulation">
  <div class="sim-title">Try it: napkin math calculator</div>
  <div class="sim-desc">Type in DAU, actions per user, payload size. The calculator does the rest: average QPS, peak QPS, daily storage, yearly storage, bandwidth.</div>
  <div class="sim-canvas" id="est-canvas">
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px">
      <div class="sim-slider">DAU (millions): <span id="est-dau-v">100</span><input type="range" min="1" max="500" value="100" id="est-dau" oninput="estCalc()"></div>
      <div class="sim-slider">Writes/user/day: <span id="est-w-v">5</span><input type="range" min="1" max="100" value="5" id="est-w" oninput="estCalc()"></div>
      <div class="sim-slider">Reads/user/day: <span id="est-r-v">200</span><input type="range" min="10" max="2000" value="200" id="est-r" oninput="estCalc()"></div>
      <div class="sim-slider">Bytes per record: <span id="est-b-v">1000</span><input type="range" min="100" max="10000" step="100" value="1000" id="est-b" oninput="estCalc()"></div>
      <div class="sim-slider">Peak factor: <span id="est-p-v">3</span>x<input type="range" min="1" max="10" value="3" id="est-p" oninput="estCalc()"></div>
      <div class="sim-slider">Replication: <span id="est-rep-v">3</span>x<input type="range" min="1" max="5" value="3" id="est-rep" oninput="estCalc()"></div>
    </div>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px;margin-top:14px">
      <span class="sim-stat"><span class="lbl">Writes/sec avg</span><span class="val" id="est-wps">-</span></span>
      <span class="sim-stat warn"><span class="lbl">Writes/sec peak</span><span class="val" id="est-wpsp">-</span></span>
      <span class="sim-stat"><span class="lbl">Reads/sec avg</span><span class="val" id="est-rps">-</span></span>
      <span class="sim-stat warn"><span class="lbl">Reads/sec peak</span><span class="val" id="est-rpsp">-</span></span>
      <span class="sim-stat good"><span class="lbl">Storage/year</span><span class="val" id="est-stor">-</span></span>
      <span class="sim-stat good"><span class="lbl">Read bandwidth peak</span><span class="val" id="est-bw">-</span></span>
    </div>
  </div>
</div>
<script>
(function(){
  function fmt(n, unit){
    if(n >= 1e12) return (n/1e12).toFixed(1)+'T '+unit;
    if(n >= 1e9) return (n/1e9).toFixed(1)+'G '+unit;
    if(n >= 1e6) return (n/1e6).toFixed(1)+'M '+unit;
    if(n >= 1e3) return (n/1e3).toFixed(1)+'K '+unit;
    return Math.round(n)+' '+unit;
  }
  function fmtBytes(n){
    if(n >= 1e15) return (n/1e15).toFixed(1)+' PB';
    if(n >= 1e12) return (n/1e12).toFixed(1)+' TB';
    if(n >= 1e9) return (n/1e9).toFixed(1)+' GB';
    if(n >= 1e6) return (n/1e6).toFixed(1)+' MB';
    return (n/1e3).toFixed(1)+' KB';
  }
  function fmtBps(n){
    if(n >= 1e9) return (n/1e9).toFixed(1)+' GB/s';
    if(n >= 1e6) return (n/1e6).toFixed(1)+' MB/s';
    return (n/1e3).toFixed(1)+' KB/s';
  }
  window.estCalc = ()=>{
    const dau = parseInt(document.getElementById('est-dau').value)*1e6;
    const w = parseInt(document.getElementById('est-w').value);
    const r = parseInt(document.getElementById('est-r').value);
    const b = parseInt(document.getElementById('est-b').value);
    const peak = parseInt(document.getElementById('est-p').value);
    const rep = parseInt(document.getElementById('est-rep').value);
    document.getElementById('est-dau-v').textContent = parseInt(document.getElementById('est-dau').value);
    document.getElementById('est-w-v').textContent = w;
    document.getElementById('est-r-v').textContent = r;
    document.getElementById('est-b-v').textContent = b;
    document.getElementById('est-p-v').textContent = peak;
    document.getElementById('est-rep-v').textContent = rep;
    const wps = (dau * w) / 100000;
    const rps = (dau * r) / 100000;
    const yearStor = dau * w * b * 365 * rep;
    const bw = rps * peak * b;
    document.getElementById('est-wps').textContent = fmt(wps,'/s');
    document.getElementById('est-wpsp').textContent = fmt(wps*peak,'/s');
    document.getElementById('est-rps').textContent = fmt(rps,'/s');
    document.getElementById('est-rpsp').textContent = fmt(rps*peak,'/s');
    document.getElementById('est-stor').textContent = fmtBytes(yearStor);
    document.getElementById('est-bw').textContent = fmtBps(bw);
  };
  estCalc();
})();
</script>

<h2>Common mistakes</h2>
<p><strong>Forgetting peak.</strong> Daily averages lie. A social network at 8 PM in California is doing 5x its average. Always multiply by 2-3 for peak.</p>
<p><strong>Ignoring read amplification.</strong> A single user fetching their feed might trigger 100 internal reads (one for each tweet, comment, like, profile picture). The user-facing read count can hide a 100x amplification.</p>
<p><strong>Forgetting replication overhead.</strong> If you replicate data three times for durability, multiply storage and write bandwidth by 3.</p>
<p><strong>Confusing bytes and bits.</strong> Network bandwidth is measured in bits per second; storage is in bytes. 1 Gbps ≠ 1 GBps. Off by 8.</p>

<div class="callout tip">
<strong>The "round to nice numbers" rule</strong>
In your head, 86,400 is annoying. 100,000 is a friend. 365 is annoying. 400 is a friend. Round generously up. Your estimates will be slightly conservative, which is exactly what you want when capacity planning.
</div>

<h2>Estimation in interviews</h2>
<p>If you skip estimation in a system design interview, the interviewer will assume you do not know how to do it. Even if it feels rushed, take three minutes after gathering requirements to do these calculations out loud. Show your work. Even if you get a number wrong, the interviewer can correct you and move on. Skipping it entirely is the actual red flag.</p>
<p>You do not need a calculator. You do not need precision. You need order of magnitude and you need to show that you reach for numbers reflexively whenever someone says "make it scalable".</p>
"""
}

TOPICS["cap-theorem"] = {
    "summary": "CAP theorem says that in a distributed system you can pick at most two of consistency, availability, and partition tolerance. In real life partitions are unavoidable, so you are really choosing between consistency and availability.",
    "keywords": "CAP theorem distributed systems consistency availability partition",
    "body": """
<h2>The most quoted, most misunderstood theorem in distributed systems</h2>
<p>You have probably heard "CAP theorem" thrown around in design discussions. Half the time the speaker is using it correctly. The other half they are wielding it like a magic spell to dismiss an idea. Let's actually understand it.</p>
<p>CAP stands for Consistency, Availability, and Partition tolerance. The theorem says you can pick at most two. The classic mistake is to think you get to choose freely. You do not. Network partitions happen whether you like them or not, so partition tolerance is forced on you. The real choice is between consistency and availability when a partition occurs.</p>

<h2>What each letter means (precisely)</h2>
<p><strong>Consistency (the C).</strong> Every read returns the most recent write, or an error. All nodes see the same data at the same time. This is "linearizability", a strict definition. It is not the same as the C in ACID, which is a different (database-level) concept. Confusing.</p>
<p><strong>Availability (the A).</strong> Every request gets a non-error response. The system is responsive. It does not guarantee the response has the latest data, only that there is a response.</p>
<p><strong>Partition tolerance (the P).</strong> The system continues to operate despite network failures between nodes. Some messages are dropped or delayed.</p>

<div class="diagram">
<svg viewBox="0 0 700 320" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="700" height="320" fill="transparent"/>
  <text x="350" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">CAP THEOREM IN PRACTICE</text>

  <!-- Two nodes -->
  <circle cx="200" cy="160" r="55" fill="#11141b" stroke="#7c5cff" stroke-width="2"/>
  <text x="200" y="155" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="14" font-weight="700">Node A</text>
  <text x="200" y="178" text-anchor="middle" fill="#34d399" font-family="JetBrains Mono,monospace" font-size="13">x = 5</text>

  <circle cx="500" cy="160" r="55" fill="#11141b" stroke="#7c5cff" stroke-width="2"/>
  <text x="500" y="155" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="14" font-weight="700">Node B</text>
  <text x="500" y="178" text-anchor="middle" fill="#fbbf24" font-family="JetBrains Mono,monospace" font-size="13">x = 3</text>

  <!-- Partition -->
  <line x1="350" y1="60" x2="350" y2="260" stroke="#f87171" stroke-width="3" stroke-dasharray="6 6"/>
  <text x="350" y="50" text-anchor="middle" fill="#f87171" font-family="Inter,sans-serif" font-size="12" font-weight="700">⚡ NETWORK PARTITION</text>

  <!-- Choices -->
  <text x="100" y="240" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">Client reads from A</text>
  <text x="100" y="258" fill="#34d399" font-family="Inter,sans-serif" font-size="12">CHOOSE A: return x=5 (stale, but fast)</text>
  <text x="100" y="276" fill="#fbbf24" font-family="Inter,sans-serif" font-size="12">CHOOSE C: refuse to answer (safe, but down)</text>

  <text x="450" y="240" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">Same dilemma on Node B</text>
  <text x="450" y="258" fill="#34d399" font-family="Inter,sans-serif" font-size="12">AP system: serves stale data</text>
  <text x="450" y="276" fill="#fbbf24" font-family="Inter,sans-serif" font-size="12">CP system: rejects until partition heals</text>
</svg>
<div class="caption">When the network splits, each node has to choose: respond with possibly stale data (AP) or refuse to respond (CP).</div>
</div>

<div class="simulation">
  <div class="sim-title">Try it: partition the network, choose your side</div>
  <div class="sim-desc">Toggle the partition. Pick CP or AP. Send writes and reads. Watch what each strategy does when the network splits.</div>
  <div class="sim-canvas" id="cap-canvas">
    <svg viewBox="0 0 700 220" id="cap-svg" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:700px;display:block;margin:auto">
      <line id="cap-link" x1="280" y1="110" x2="420" y2="110" stroke="#34d399" stroke-width="3"/>
      <text id="cap-link-label" x="350" y="100" text-anchor="middle" fill="#34d399" font-size="11" font-weight="600">in sync</text>
      <circle cx="200" cy="110" r="50" fill="#11141b" stroke="#7c5cff" stroke-width="2"/>
      <text x="200" y="105" text-anchor="middle" fill="#e7ecf3" font-size="13" font-weight="700">Node A</text>
      <text id="cap-a-val" x="200" y="128" text-anchor="middle" fill="#34d399" font-family="JetBrains Mono,monospace" font-size="14">x = null</text>
      <circle cx="500" cy="110" r="50" fill="#11141b" stroke="#7c5cff" stroke-width="2"/>
      <text x="500" y="105" text-anchor="middle" fill="#e7ecf3" font-size="13" font-weight="700">Node B</text>
      <text id="cap-b-val" x="500" y="128" text-anchor="middle" fill="#34d399" font-family="JetBrains Mono,monospace" font-size="14">x = null</text>
    </svg>
  </div>
  <div class="sim-controls">
    <button class="sim-btn danger" onclick="capPartition()" id="cap-part-btn">Trigger partition</button>
    <span class="sim-toggle">Mode:
      <button class="sim-btn primary" id="cap-mode-cp" onclick="capSetMode('CP')">CP</button>
      <button class="sim-btn" id="cap-mode-ap" onclick="capSetMode('AP')">AP</button>
    </span>
    <button class="sim-btn" onclick="capWrite('A', Math.floor(Math.random()*100))">Write to A</button>
    <button class="sim-btn" onclick="capRead('B')">Read from B</button>
    <button class="sim-btn" onclick="capReset()">Reset</button>
  </div>
  <div class="sim-log" id="cap-log"></div>
</div>
<script>
(function(){
  const state = { partitioned: false, mode: 'CP', a: null, b: null };
  const log = (msg, cls='') => {
    const el = document.getElementById('cap-log');
    const div = document.createElement('div');
    div.className = cls;
    div.textContent = '> ' + msg;
    el.insertBefore(div, el.firstChild);
    while(el.children.length > 30) el.removeChild(el.lastChild);
  };
  const render = () => {
    document.getElementById('cap-a-val').textContent = 'x = ' + (state.a===null?'null':state.a);
    document.getElementById('cap-b-val').textContent = 'x = ' + (state.b===null?'null':state.b);
    document.getElementById('cap-a-val').setAttribute('fill', state.partitioned && state.a !== state.b ? '#fbbf24' : '#34d399');
    document.getElementById('cap-b-val').setAttribute('fill', state.partitioned && state.a !== state.b ? '#fbbf24' : '#34d399');
    document.getElementById('cap-link').setAttribute('stroke', state.partitioned ? '#f87171' : '#34d399');
    document.getElementById('cap-link').setAttribute('stroke-dasharray', state.partitioned ? '8 6' : '0');
    document.getElementById('cap-link-label').textContent = state.partitioned ? 'PARTITIONED' : 'in sync';
    document.getElementById('cap-link-label').setAttribute('fill', state.partitioned ? '#f87171' : '#34d399');
    document.getElementById('cap-part-btn').textContent = state.partitioned ? 'Heal partition' : 'Trigger partition';
    document.getElementById('cap-mode-cp').classList.toggle('primary', state.mode==='CP');
    document.getElementById('cap-mode-ap').classList.toggle('primary', state.mode==='AP');
  };
  window.capPartition = () => {
    state.partitioned = !state.partitioned;
    log(state.partitioned ? 'Network partition: A and B can not talk' : 'Partition healed; nodes will reconcile', state.partitioned ? 'err' : 'ok');
    if (!state.partitioned) {
      const winner = state.a !== null ? state.a : state.b;
      state.a = state.b = winner;
      log('Reconcile: x = ' + winner + ' on both nodes', 'info');
    }
    render();
  };
  window.capSetMode = (m) => { state.mode = m; log('Mode set to ' + m, 'info'); render(); };
  window.capWrite = (node, val) => {
    if (!state.partitioned) {
      state.a = state.b = val;
      log('WRITE x=' + val + ' replicated to both nodes', 'ok');
    } else {
      if (state.mode === 'CP') {
        log('WRITE rejected (CP refuses while partitioned)', 'err');
      } else {
        if (node === 'A') state.a = val; else state.b = val;
        log('WRITE x=' + val + ' on ' + node + ' only (AP accepts, will diverge)', 'warn');
      }
    }
    render();
  };
  window.capRead = (node) => {
    if (!state.partitioned) {
      log('READ ' + node + ' returns x=' + (node==='A'?state.a:state.b) + ' (consistent)', 'ok');
    } else {
      if (state.mode === 'CP') {
        log('READ rejected on ' + node + ' (CP refuses while partitioned)', 'err');
      } else {
        const v = node==='A'?state.a:state.b;
        log('READ ' + node + ' returns x=' + v + ' (AP, may be stale)', 'warn');
      }
    }
  };
  window.capReset = () => { state.a=state.b=null; state.partitioned=false; state.mode='CP'; document.getElementById('cap-log').innerHTML=''; render(); log('Reset', 'info'); };
  render();
})();
</script>

<h2>Why partition tolerance is not optional</h2>
<p>This is the part most articles get wrong. People talk about "CA" databases. There is no such thing in a real distributed system. The moment you have multiple machines connected by a network, partitions can happen. They will happen. Not might, will. Networks are unreliable.</p>
<p>So the realistic framing is: when (not if) a partition occurs, do you choose consistency (refuse to serve until you can talk to your peers) or availability (keep serving but maybe with stale data)?</p>

<h2>CP systems: consistency over availability</h2>
<p>A CP system says: if I cannot guarantee you the latest data, I will return an error rather than risk lying. This is what banks do. If two servers in a bank cannot communicate to verify your balance, they would rather refuse the transaction than risk letting you withdraw twice.</p>
<p>Examples: traditional relational databases in single-leader mode (Postgres, MySQL with strict replication), MongoDB with strong read concern, HBase, etcd, Zookeeper.</p>
<p>You pick CP when correctness matters more than uptime: payments, inventory, leader election.</p>

<h2>AP systems: availability over consistency</h2>
<p>An AP system says: I'll always answer, even if my answer is a few seconds out of date. The reasoning is: a slightly stale answer is better than no answer, especially for the user experience. We will eventually reconcile.</p>
<p>Examples: DynamoDB (in default mode), Cassandra, CouchDB, most DNS systems, most CDNs.</p>
<p>You pick AP when staleness is tolerable but downtime is not: social feeds, product catalogs, analytics, shopping cart counts.</p>

<h2>The trade-off in real life</h2>
<p>Real systems are not uniformly CP or AP. They make different choices per operation. A bank's account balance read might be CP. The bank's "recent transactions" list might be AP. Same database, different consistency requirement per query.</p>
<p>Modern databases like CockroachDB and Spanner offer strong consistency at the cost of higher latency and slightly reduced availability during partitions. Cassandra lets you tune consistency per query (QUORUM reads vs ONE reads). The line is not bright; it's a knob.</p>

<h2>PACELC: the underrated extension</h2>
<p>CAP only describes behavior under partition. PACELC adds: even when there is no partition (the Else case), there is a trade-off between Latency and Consistency. To get strong consistency you need to coordinate among replicas, which adds latency. Even on a healthy network you are choosing.</p>
<p>So the full picture for any distributed database is two letters:</p>
<ul>
<li>If a partition (P), do you choose A or C?</li>
<li>Else (E), do you choose L or C?</li>
</ul>
<p>Cassandra is PA/EL: under partition it picks availability; on healthy network it picks low latency. Spanner is PC/EC: it picks consistency in both cases (and pays in latency). DynamoDB is PA/EL by default but can be tuned.</p>

<div class="callout warn">
<strong>Common misuse</strong>
"We can't guarantee strong consistency because of CAP" is sometimes said about a single-region single-database setup. That is not what CAP says. CAP applies once you have replicas across a network. A single Postgres instance is not subject to CAP, it just has its own (different) consistency model.
</div>

<h2>How a senior architect thinks about CAP in design</h2>
<p>The trick is to not pick a single C/A/P answer for the whole system. You break the system into operations and ask, per operation:</p>
<ol>
<li>If a partition occurs and the user attempts this operation, what is the right behavior?</li>
<li>What is the cost of staleness here? Seconds? Minutes? Catastrophic?</li>
<li>What is the cost of unavailability here? User impatience? Lost revenue? Lawsuit?</li>
</ol>
<p>For a chat app: showing old messages during a partition is fine (AP). Sending a new message that gets ack'd to the user but lost is not fine. So reads are AP, writes are CP-ish (require ack from the leader before returning).</p>
<p>For a shopping cart: adding items can be AP (eventually merged). Checkout (charging the card) must be CP.</p>

<h2>What to remember</h2>
<p>CAP is a constraint, not a recipe. It tells you that in a distributed system, when the network breaks, you have to choose between two flavors of bad. Naming the choice consciously is the value. The number of incidents I have seen caused by engineers assuming "we get all three" is humbling. You do not. Pick.</p>
"""
}

TOPICS["acid-vs-base"] = {
    "summary": "ACID guarantees mean transactions are airtight, at the cost of speed and scale. BASE relaxes those guarantees in exchange for performance and availability. Real systems pick by use case, not by ideology.",
    "keywords": "ACID BASE transactions consistency database",
    "body": """
<h2>Two philosophies of data correctness</h2>
<p>When databases first emerged, they were all built around one promise: when I commit a transaction, the data is correct. Period. This gave us ACID. Decades later, when web-scale applications hit limits that ACID-strict databases couldn't meet, a softer philosophy emerged: BASE. They are not enemies, they are different choices for different problems.</p>

<h2>ACID, in plain English</h2>
<p>ACID is the guarantee profile of traditional relational databases. Postgres, MySQL, Oracle, SQL Server. Four letters, four promises.</p>

<h3>A — Atomicity</h3>
<p>A transaction is all-or-nothing. If you transfer $50 from Alice to Bob, both the debit and the credit happen, or neither does. There is no "Alice was debited but Bob was never credited" middle state. If anything fails, the database rolls back to the pre-transaction state.</p>

<h3>C — Consistency (database flavor, not CAP flavor)</h3>
<p>The database moves from one valid state to another. Constraints (foreign keys, NOT NULL, CHECK) are never violated. If you have a constraint that account balances cannot be negative, no transaction is allowed to leave a balance negative. Note: the C in ACID is about constraints. The C in CAP is about replicas. Two different Cs. Confusing.</p>

<h3>I — Isolation</h3>
<p>Concurrent transactions do not see each other's intermediate state. If two transactions run at the same time, the result should be the same as if they ran one after the other in some order. Isolation has levels (Read Uncommitted, Read Committed, Repeatable Read, Serializable) that trade off correctness vs throughput.</p>

<h3>D — Durability</h3>
<p>Once a transaction is committed, it survives crashes, power loss, anything. Usually achieved by writing to a write-ahead log (WAL) on disk before acknowledging the commit.</p>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="700" height="280" fill="transparent"/>
  <text x="180" y="30" text-anchor="middle" fill="#7c5cff" font-family="Inter,sans-serif" font-size="14" font-weight="700">ACID</text>
  <text x="180" y="48" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Strong, slow, safe</text>

  <rect x="40" y="65" width="280" height="32" rx="6" fill="#11141b" stroke="#7c5cff"/>
  <text x="180" y="86" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">Atomicity — all or nothing</text>
  <rect x="40" y="105" width="280" height="32" rx="6" fill="#11141b" stroke="#7c5cff"/>
  <text x="180" y="126" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">Consistency — constraints hold</text>
  <rect x="40" y="145" width="280" height="32" rx="6" fill="#11141b" stroke="#7c5cff"/>
  <text x="180" y="166" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">Isolation — no dirty reads</text>
  <rect x="40" y="185" width="280" height="32" rx="6" fill="#11141b" stroke="#7c5cff"/>
  <text x="180" y="206" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">Durability — survives crash</text>
  <text x="180" y="245" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">Banks · Inventory · Bookings</text>

  <text x="520" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">BASE</text>
  <text x="520" y="48" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">Loose, fast, scalable</text>

  <rect x="380" y="65" width="280" height="32" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="520" y="86" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">Basically Available</text>
  <rect x="380" y="105" width="280" height="32" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="520" y="126" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">Soft state — may change over time</text>
  <rect x="380" y="145" width="280" height="32" rx="6" fill="#11141b" stroke="#22d3ee"/>
  <text x="520" y="166" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">Eventually consistent</text>
  <rect x="380" y="185" width="280" height="32" rx="6" fill="#11141b" stroke="#11141b"/>
  <text x="520" y="206" text-anchor="middle" fill="#6b7280" font-family="Inter,sans-serif" font-size="12" font-style="italic">Trade safety for scale</text>
  <text x="520" y="245" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">Feeds · Catalogs · Analytics</text>
</svg>
<div class="caption">ACID and BASE describe different priorities. Strict correctness vs scale and availability.</div>
</div>

<h2>BASE, in plain English</h2>
<p>BASE was coined when systems like Amazon's shopping platform realized that strict ACID across thousands of nodes was making their site unavailable too often. They softened the contract.</p>

<h3>BA — Basically Available</h3>
<p>The system answers most of the time, even during partial failures. It might give you a stale answer, but you get an answer.</p>

<h3>S — Soft state</h3>
<p>The data may change over time without input, because of replication and reconciliation happening in the background.</p>

<h3>E — Eventually consistent</h3>
<p>If no new updates are made, given enough time, all replicas will converge to the same value. Reads in the meantime might be stale.</p>

<p>BASE systems trade strict correctness for availability and scale. They scale horizontally beautifully because they do not need expensive coordination on every write.</p>

<h2>The honest trade-off table</h2>
<table>
<tr><th>Property</th><th>ACID</th><th>BASE</th></tr>
<tr><td>Consistency</td><td>Strong, immediate</td><td>Eventual, possibly delayed</td></tr>
<tr><td>Availability</td><td>Lower (will refuse on partition)</td><td>Higher (keeps serving)</td></tr>
<tr><td>Throughput</td><td>Lower (locks, coordination)</td><td>Higher (no global locks)</td></tr>
<tr><td>Scale</td><td>Vertical or sharded</td><td>Horizontal, easy</td></tr>
<tr><td>Reasoning</td><td>Easy (linear timeline)</td><td>Hard (concurrent versions)</td></tr>
<tr><td>Typical engine</td><td>Postgres, MySQL, Oracle</td><td>Cassandra, Dynamo, Couch</td></tr>
</table>

<div class="simulation">
  <div class="sim-title">Try it: two concurrent withdrawals</div>
  <div class="sim-desc">Alice's account starts at $100. Two withdrawals of $80 hit at the same time. Pick ACID or BASE and watch what happens.</div>
  <div class="sim-canvas">
    <div style="display:flex;gap:14px;align-items:center;flex-wrap:wrap">
      <span class="sim-stat"><span class="lbl">Mode</span><span class="val" id="ab-mode">ACID</span></span>
      <span class="sim-stat" id="ab-bal-stat"><span class="lbl">Balance (final)</span><span class="val" id="ab-bal">$100</span></span>
      <span class="sim-stat good"><span class="lbl">Tx success</span><span class="val" id="ab-ok">0</span></span>
      <span class="sim-stat bad"><span class="lbl">Tx failed/rolled back</span><span class="val" id="ab-fail">0</span></span>
    </div>
    <div style="display:flex;gap:10px;margin-top:14px;flex-wrap:wrap">
      <div style="flex:1;min-width:200px;background:#0e1117;border:1px solid #1a1f2b;border-radius:8px;padding:10px">
        <div style="color:#7c5cff;font-weight:700">Tx 1: withdraw $80</div>
        <div id="ab-t1" style="color:#9aa3b2;font-size:12px;margin-top:6px;font-family:JetBrains Mono,monospace">idle</div>
      </div>
      <div style="flex:1;min-width:200px;background:#0e1117;border:1px solid #1a1f2b;border-radius:8px;padding:10px">
        <div style="color:#22d3ee;font-weight:700">Tx 2: withdraw $80</div>
        <div id="ab-t2" style="color:#9aa3b2;font-size:12px;margin-top:6px;font-family:JetBrains Mono,monospace">idle</div>
      </div>
    </div>
    <div class="sim-log" id="ab-log"></div>
  </div>
  <div class="sim-controls">
    <button class="sim-btn" onclick="abMode('ACID')">ACID mode</button>
    <button class="sim-btn" onclick="abMode('BASE')">BASE mode</button>
    <button class="sim-btn primary" onclick="abRun()">Run both transactions</button>
    <button class="sim-btn" onclick="abReset()">Reset</button>
  </div>
</div>
<script>
(function(){
  let mode = 'ACID', bal = 100, ok = 0, fail = 0;
  function log(m){ const el = document.getElementById('ab-log'); el.innerHTML += '<div>'+m+'</div>'; el.scrollTop = el.scrollHeight; }
  function render(){
    document.getElementById('ab-mode').textContent = mode;
    document.getElementById('ab-bal').textContent = '$'+bal;
    document.getElementById('ab-ok').textContent = ok;
    document.getElementById('ab-fail').textContent = fail;
  }
  window.abMode = (m)=>{ mode = m; render(); log('mode set to '+m); };
  window.abReset = ()=>{ bal=100; ok=0; fail=0; document.getElementById('ab-t1').textContent='idle'; document.getElementById('ab-t2').textContent='idle'; document.getElementById('ab-log').innerHTML=''; render(); };
  window.abRun = ()=>{
    const t1 = document.getElementById('ab-t1'), t2 = document.getElementById('ab-t2');
    t1.textContent = 'reading balance...'; t2.textContent = 'reading balance...';
    log('--- new run, mode='+mode+', balance=$'+bal+' ---');
    setTimeout(()=>{
      const read1 = bal, read2 = bal;
      t1.textContent = 'read $'+read1+', writing $'+(read1-80)+'...';
      t2.textContent = 'read $'+read2+', writing $'+(read2-80)+'...';
      log('Tx1 reads $'+read1+', Tx2 reads $'+read2);
      setTimeout(()=>{
        if(mode === 'ACID'){
          // serializable: only one wins, the other rolls back on conflict
          bal = read1 - 80;
          ok += 1;
          fail += 1;
          t1.style.color = '#34d399'; t1.textContent = 'COMMIT $'+bal;
          t2.style.color = '#f87171'; t2.textContent = 'ROLLBACK (would overdraw)';
          log('ACID: Tx1 commits, Tx2 detects conflict and rolls back. Final $'+bal);
        } else {
          // BASE: both write, last-write-wins, lost update
          bal = Math.min(read1-80, read2-80);
          ok += 2;
          t1.style.color = '#34d399'; t1.textContent = 'wrote $'+(read1-80);
          t2.style.color = '#34d399'; t2.textContent = 'wrote $'+(read2-80);
          log('BASE: both Tx commit, last-write-wins. Lost update! Balance went $100 -> $'+bal+' (should be $-60).');
        }
        render();
      }, 600);
    }, 400);
  };
  render();
})();
</script>

<h2>How to actually choose</h2>
<p>Forget ideology. Look at the operation, not the system. A single application uses both, deliberately.</p>
<p><strong>Pick ACID when:</strong> money is involved, inventory is involved, regulatory compliance is involved, the business cost of a wrong answer is high. Bank transactions, e-commerce orders, medical records, plane bookings.</p>
<p><strong>Pick BASE when:</strong> staleness is tolerable, scale is large, availability matters more than precision. Social feeds, like counts, view counts, product reviews, real-time analytics dashboards.</p>

<h2>Hybrid in the wild</h2>
<p>Amazon famously runs an ACID database for the order/payment write path and a BASE eventually-consistent system for product reviews and "customers who bought this also bought" recommendations. Same company, both styles, on purpose.</p>
<p>Many modern databases let you mix per query. Cassandra lets you use a CONSISTENCY level of QUORUM (almost ACID-like for that operation) or ONE (full BASE). Spanner offers ACID at planetary scale by using atomic clocks and Paxos, but pays in latency.</p>

<div class="callout tip">
<strong>The senior decision</strong>
The question is rarely "should our database be ACID or BASE". It's "for this specific operation, what is the cost if a user reads stale data, and what is the cost if the operation is rejected during a problem?" Walk those two costs and the right level of consistency falls out.
</div>

<h2>Misconception: NoSQL means BASE</h2>
<p>Not anymore. Many modern NoSQL databases (MongoDB, DynamoDB) offer ACID-like guarantees within a document or with explicit transaction support. The line between SQL and NoSQL has blurred. Pay attention to the consistency model the database actually offers, not the marketing label.</p>

<h2>The simplest way to remember it</h2>
<p>ACID is what your bank wants. BASE is what your Twitter feed needs. Most real systems pick ACID for the small set of money-and-inventory operations and BASE for the rest. The skill is knowing which is which without thinking about it.</p>
"""
}
