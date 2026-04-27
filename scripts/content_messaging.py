TOPICS = {}

TOPICS["message-queues"] = {
    "summary": "A message queue lets one service send work to another without waiting for it. The producer drops a message in the queue and moves on. A consumer picks it up later. The whole system gets more resilient and more scalable.",
    "keywords": "message queue rabbitmq sqs producer consumer async",
    "body": """
<h2>The blocking problem</h2>
<p>Imagine a sign-up flow that does five things: create the user, send a welcome email, create a default workspace, send analytics events, warm up some caches. If you do all five synchronously inside the HTTP request, the user waits for all of them. Worse, if the email service is down, sign-up fails entirely.</p>
<p>The fix: do only the essential work inside the request and queue the rest. The user gets a fast response. The other work happens when it can.</p>

<h2>What a queue gives you</h2>
<ol>
<li><strong>Decoupling.</strong> Producer and consumer don't need to be running at the same time, on the same machine, or even at the same speed.</li>
<li><strong>Buffering.</strong> Traffic spikes get absorbed by the queue. Consumers process at their own pace.</li>
<li><strong>Retries.</strong> If a consumer crashes, the message stays in the queue and is redelivered.</li>
<li><strong>Workload spreading.</strong> Multiple consumers pull from the same queue, parallelizing work.</li>
</ol>

<div class="diagram">
<svg viewBox="0 0 700 240" xmlns="http://www.w3.org/2000/svg">
  <rect x="40" y="100" width="120" height="50" rx="8" fill="#11141b" stroke="#7c5cff"/>
  <text x="100" y="130" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">Producer</text>

  <rect x="240" y="80" width="220" height="90" rx="10" fill="#11141b" stroke="#22d3ee" stroke-width="2"/>
  <text x="350" y="105" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="13" font-weight="700">QUEUE</text>
  <rect x="260" y="120" width="32" height="32" rx="4" fill="#161a23" stroke="#22d3ee"/>
  <rect x="296" y="120" width="32" height="32" rx="4" fill="#161a23" stroke="#22d3ee"/>
  <rect x="332" y="120" width="32" height="32" rx="4" fill="#161a23" stroke="#22d3ee"/>
  <rect x="368" y="120" width="32" height="32" rx="4" fill="#161a23" stroke="#22d3ee"/>
  <rect x="404" y="120" width="32" height="32" rx="4" fill="#161a23" stroke="#22d3ee"/>

  <rect x="540" y="50" width="120" height="40" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="600" y="75" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Worker 1</text>

  <rect x="540" y="105" width="120" height="40" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="600" y="130" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Worker 2</text>

  <rect x="540" y="160" width="120" height="40" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="600" y="185" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Worker 3</text>

  <line x1="160" y1="125" x2="240" y2="125" stroke="#7c5cff" marker-end="url(#mqA)"/>
  <line x1="460" y1="115" x2="540" y2="70" stroke="#34d399" marker-end="url(#mqB)"/>
  <line x1="460" y1="125" x2="540" y2="125" stroke="#34d399" marker-end="url(#mqB)"/>
  <line x1="460" y1="135" x2="540" y2="180" stroke="#34d399" marker-end="url(#mqB)"/>

  <defs>
    <marker id="mqA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#7c5cff"/></marker>
    <marker id="mqB" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#34d399"/></marker>
  </defs>
</svg>
<div class="caption">One producer, one queue, many workers. The classic shape.</div>
</div>

<div class="simulation">
  <div class="sim-title">Try it: producer, queue, and consumers</div>
  <div class="sim-desc">Producer pumps messages every 200ms. Each consumer takes 500ms per message. Watch the queue depth grow, then add consumers and watch it drain.</div>
  <div class="sim-canvas">
    <div style="display:flex;gap:14px;flex-wrap:wrap">
      <span class="sim-stat warn"><span class="lbl">Queue depth</span><span class="val" id="mq-q">0</span></span>
      <span class="sim-stat"><span class="lbl">Consumers</span><span class="val" id="mq-c">1</span></span>
      <span class="sim-stat good"><span class="lbl">Processed</span><span class="val" id="mq-p">0</span></span>
      <span class="sim-stat"><span class="lbl">Producer rate</span><span class="val" id="mq-pr">5/s</span></span>
    </div>
    <div id="mq-bar" style="height:12px;background:#1f2430;border-radius:6px;margin-top:14px;overflow:hidden"><div id="mq-fill" style="height:12px;width:0%;background:linear-gradient(90deg,#34d399,#fbbf24,#f87171);transition:width 0.3s"></div></div>
    <div id="mq-workers" style="display:flex;gap:10px;margin-top:14px;flex-wrap:wrap"></div>
  </div>
  <div class="sim-controls">
    <button class="sim-btn primary" onclick="mqStart()">Start producer</button>
    <button class="sim-btn" onclick="mqStop()">Stop producer</button>
    <button class="sim-btn" onclick="mqAddC()">Add consumer</button>
    <button class="sim-btn" onclick="mqRemC()">Remove consumer</button>
    <button class="sim-btn danger" onclick="mqReset()">Reset</button>
  </div>
</div>
<script>
(function(){
  let queue = 0, processed = 0, consumers = [{busy:false}], prodTimer = null;
  function render(){
    document.getElementById('mq-q').textContent = queue;
    document.getElementById('mq-c').textContent = consumers.length;
    document.getElementById('mq-p').textContent = processed;
    document.getElementById('mq-fill').style.width = Math.min(100, queue*2)+'%';
    document.getElementById('mq-workers').innerHTML = consumers.map((c,i)=>'<div style="background:#0e1117;border:1px solid '+(c.busy?'#34d399':'#1a1f2b')+';border-radius:6px;padding:6px 10px;color:'+(c.busy?'#34d399':'#9aa3b2')+';font-size:12px">W'+i+': '+(c.busy?'processing':'idle')+'</div>').join('');
  }
  function tickConsumer(c){
    if(c.busy || queue === 0) return;
    c.busy = true;
    queue--;
    render();
    setTimeout(()=>{ c.busy = false; processed++; render(); tickConsumer(c); }, 500);
  }
  function tryAll(){ consumers.forEach(tickConsumer); }
  setInterval(tryAll, 100);
  window.mqStart = ()=>{
    if(prodTimer) return;
    prodTimer = setInterval(()=>{ queue++; render(); }, 200);
  };
  window.mqStop = ()=>{ if(prodTimer){ clearInterval(prodTimer); prodTimer = null; } };
  window.mqAddC = ()=>{ consumers.push({busy:false}); render(); };
  window.mqRemC = ()=>{ if(consumers.length > 1){ consumers.pop(); render(); } };
  window.mqReset = ()=>{ if(prodTimer){ clearInterval(prodTimer); prodTimer = null; } queue=0; processed=0; consumers=[{busy:false}]; render(); };
  render();
})();
</script>

<h2>Delivery semantics</h2>
<p>Three guarantees, ranked by difficulty:</p>
<ul>
<li><strong>At most once.</strong> Message may be lost but never duplicated. Easy. Used when occasional drops are fine.</li>
<li><strong>At least once.</strong> Message is delivered, possibly multiple times. The default for most queues. Requires consumers to be idempotent.</li>
<li><strong>Exactly once.</strong> The holy grail. Hard in distributed systems. Often achieved through at-least-once + idempotency rather than truly once.</li>
</ul>

<h2>Common gotchas</h2>
<p><strong>Poison messages.</strong> A bad message that crashes every worker. Without a dead-letter queue, you process it forever. Always configure a DLQ.</p>
<p><strong>Ordering.</strong> Most queues do not guarantee order across consumers. If order matters per-key, partition by key (Kafka does this naturally; SQS has FIFO queues for it).</p>
<p><strong>Backpressure.</strong> If producers outpace consumers forever, the queue grows without bound. Set max length, alert on lag, scale consumers.</p>

<div class="callout tip">
<strong>Tools to know</strong>
RabbitMQ for traditional routing-rich messaging. AWS SQS for the simplest hosted queue you can imagine. Redis Streams for lightweight cases. Kafka for high-throughput streams (covered next). NATS for fast pub/sub.
</div>

<p>Queues turn brittle synchronous flows into resilient asynchronous ones. The price: harder reasoning. Trace IDs become essential. Idempotency becomes essential. The investment usually pays off the first time a downstream service has a bad day.</p>
"""
}

TOPICS["pub-sub-kafka"] = {
    "summary": "Pub/sub broadcasts a message to many interested consumers. Kafka takes that idea, makes it durable, partitioned, and replayable. It is the backbone of modern data pipelines.",
    "keywords": "pub sub kafka topic partition broker stream",
    "body": """
<h2>Queue vs pub/sub</h2>
<p>A queue is one-to-one. A message put in by a producer is consumed by exactly one worker. Pub/sub is one-to-many. A message published to a topic is delivered to every subscriber.</p>
<p>Pub/sub fits when many parts of your system care about the same event. A user signs up; the analytics service wants to know, the email service wants to know, the recommendation service wants to know. With pub/sub each one subscribes; the producer doesn't even know they exist.</p>

<h2>Kafka: pub/sub on steroids</h2>
<p>Kafka is the de facto pub/sub system at scale. It has three core ideas:</p>
<ol>
<li><strong>Topic.</strong> A named log of messages. Producers append; consumers read.</li>
<li><strong>Partition.</strong> Each topic is split into partitions. Different partitions live on different brokers, enabling horizontal scale.</li>
<li><strong>Offset.</strong> Each consumer tracks where it is in each partition. Messages aren't deleted on read; they expire by time or size.</li>
</ol>

<h2>The append-only log mental model</h2>
<p>Kafka is not a queue, despite being used like one. It is a distributed, replicated, append-only log. Producers add to the end. Consumers read from any position they like. Messages stick around for the retention period (often 7 days), so multiple consumers can read the same data at different speeds, even replay history.</p>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <text x="350" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">KAFKA TOPIC WITH PARTITIONS</text>

  <text x="60" y="70" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">P0</text>
  <rect x="90" y="55" width="36" height="30" rx="3" fill="#11141b" stroke="#22d3ee"/>
  <rect x="128" y="55" width="36" height="30" rx="3" fill="#11141b" stroke="#22d3ee"/>
  <rect x="166" y="55" width="36" height="30" rx="3" fill="#11141b" stroke="#22d3ee"/>
  <rect x="204" y="55" width="36" height="30" rx="3" fill="#11141b" stroke="#22d3ee"/>
  <rect x="242" y="55" width="36" height="30" rx="3" fill="#11141b" stroke="#22d3ee"/>
  <rect x="280" y="55" width="36" height="30" rx="3" fill="#11141b" stroke="#22d3ee"/>

  <text x="60" y="120" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">P1</text>
  <rect x="90" y="105" width="36" height="30" rx="3" fill="#11141b" stroke="#22d3ee"/>
  <rect x="128" y="105" width="36" height="30" rx="3" fill="#11141b" stroke="#22d3ee"/>
  <rect x="166" y="105" width="36" height="30" rx="3" fill="#11141b" stroke="#22d3ee"/>
  <rect x="204" y="105" width="36" height="30" rx="3" fill="#11141b" stroke="#22d3ee"/>

  <text x="60" y="170" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="12">P2</text>
  <rect x="90" y="155" width="36" height="30" rx="3" fill="#11141b" stroke="#22d3ee"/>
  <rect x="128" y="155" width="36" height="30" rx="3" fill="#11141b" stroke="#22d3ee"/>
  <rect x="166" y="155" width="36" height="30" rx="3" fill="#11141b" stroke="#22d3ee"/>
  <rect x="204" y="155" width="36" height="30" rx="3" fill="#11141b" stroke="#22d3ee"/>
  <rect x="242" y="155" width="36" height="30" rx="3" fill="#11141b" stroke="#22d3ee"/>

  <text x="200" y="210" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11" text-anchor="middle">offset 0 → ∞ (append only)</text>

  <rect x="430" y="55" width="200" height="36" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="530" y="78" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Consumer A (offset 4)</text>

  <rect x="430" y="100" width="200" height="36" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="530" y="123" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Consumer B (offset 6)</text>

  <rect x="430" y="145" width="200" height="36" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="530" y="168" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Consumer C (offset 0, replay)</text>

  <text x="530" y="220" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">each consumer tracks its own position</text>
</svg>
<div class="caption">Topic split into partitions. Each consumer group reads at its own pace.</div>
</div>

<h2>Consumer groups</h2>
<p>A consumer group is a set of consumers that cooperatively read a topic. Kafka assigns each partition to one consumer in the group. To scale, add more consumers (up to the partition count). Multiple consumer groups can independently read the same topic without affecting each other.</p>

<h2>Why people pick Kafka</h2>
<ul>
<li>Massive throughput (hundreds of MB/sec per broker).</li>
<li>Durable, replicated, replayable.</li>
<li>Excellent for event sourcing, audit logs, analytics pipelines, change data capture.</li>
<li>Rich ecosystem (Connect, Streams, KSQL).</li>
</ul>

<h2>Why people regret picking Kafka</h2>
<ul>
<li>Operationally complex. Brokers, ZooKeeper or KRaft, partitions, replication factor.</li>
<li>Overkill for low-volume work. RabbitMQ or SQS are easier.</li>
<li>Rebalancing storms during deploys can stall consumers.</li>
</ul>

<div class="callout warn">
<strong>Pick the partition key carefully</strong>
The partition is decided by hashing the message key. Same key → same partition → guaranteed ordering. Pick a key that gives you ordering where you need it (user_id, order_id) and even distribution otherwise.
</div>

<h2>Alternatives</h2>
<p>AWS Kinesis, Google Pub/Sub, Apache Pulsar, Redpanda. Each has its angle. Pulsar separates compute from storage. Redpanda is Kafka-API-compatible without ZooKeeper. Kinesis is hosted simplicity. Pick by operational fit.</p>
"""
}

TOPICS["event-driven-architecture"] = {
    "summary": "In an event-driven architecture, services don't call each other. They emit events and react to events. Looser coupling, more resilience, and a different way of thinking about state.",
    "keywords": "event driven architecture EDA events choreography orchestration",
    "body": """
<h2>From requests to events</h2>
<p>The traditional way: when something happens, you call the next service directly. The order service calls the payment service, which calls the inventory service, which calls the shipping service. A chain of synchronous calls. If any link breaks, the whole flow fails.</p>
<p>The event-driven way: when something happens, you emit an event. <em>OrderPlaced</em>. Other services that care subscribe and react. The order service doesn't know who is listening. It doesn't wait. It moves on.</p>

<h2>The shift in thinking</h2>
<p>Events describe facts: "user signed up", "payment captured", "shipment dispatched". They are immutable. They happened. Other services consume them, possibly storing their own derived state.</p>
<p>This is a deep shift. In the request world, you have one shared truth in a database. In the event world, each service has its own view of the world built from events. Loose coupling at the cost of harder reasoning.</p>

<h2>Choreography vs orchestration</h2>
<p><strong>Choreography.</strong> Each service listens for events and reacts. No central coordinator. Decentralized, resilient, but the overall flow is hard to see in any one place.</p>
<p><strong>Orchestration.</strong> A central workflow service tells each step what to do. Easier to visualize and debug. Re-introduces coupling to the orchestrator. Tools: Temporal, AWS Step Functions, Camunda.</p>
<p>Most real systems use a mix. Choreography for natural domain events; orchestration for complex multi-step business processes (especially those that need rollback).</p>

<div class="diagram">
<svg viewBox="0 0 700 280" xmlns="http://www.w3.org/2000/svg">
  <text x="350" y="30" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="14" font-weight="700">EVENT-DRIVEN FLOW</text>

  <rect x="40" y="120" width="120" height="50" rx="8" fill="#11141b" stroke="#7c5cff"/>
  <text x="100" y="150" text-anchor="middle" fill="#e7ecf3" font-family="Inter,sans-serif" font-size="13">Order svc</text>

  <rect x="240" y="120" width="200" height="50" rx="8" fill="#11141b" stroke="#22d3ee" stroke-width="2"/>
  <text x="340" y="143" text-anchor="middle" fill="#22d3ee" font-family="Inter,sans-serif" font-size="13" font-weight="700">EVENT BUS</text>
  <text x="340" y="160" text-anchor="middle" fill="#9aa3b2" font-family="Inter,sans-serif" font-size="11">OrderPlaced</text>

  <rect x="500" y="60" width="160" height="36" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="580" y="83" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Payment svc</text>

  <rect x="500" y="105" width="160" height="36" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="580" y="128" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Inventory svc</text>

  <rect x="500" y="150" width="160" height="36" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="580" y="173" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Email svc</text>

  <rect x="500" y="195" width="160" height="36" rx="6" fill="#11141b" stroke="#34d399"/>
  <text x="580" y="218" text-anchor="middle" fill="#34d399" font-family="Inter,sans-serif" font-size="12">Analytics svc</text>

  <line x1="160" y1="145" x2="240" y2="145" stroke="#7c5cff" marker-end="url(#edaA)"/>
  <line x1="440" y1="135" x2="500" y2="80" stroke="#34d399" marker-end="url(#edaB)"/>
  <line x1="440" y1="140" x2="500" y2="125" stroke="#34d399" marker-end="url(#edaB)"/>
  <line x1="440" y1="150" x2="500" y2="170" stroke="#34d399" marker-end="url(#edaB)"/>
  <line x1="440" y1="155" x2="500" y2="215" stroke="#34d399" marker-end="url(#edaB)"/>

  <defs>
    <marker id="edaA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#7c5cff"/></marker>
    <marker id="edaB" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#34d399"/></marker>
  </defs>
</svg>
<div class="caption">One event, many reactors. The producer doesn't know or care who is listening.</div>
</div>

<h2>Event sourcing (briefly)</h2>
<p>A specific style of EDA: store all changes as events, never overwrite. The current state is derived by replaying events. Powerful for audit, time-travel, and debugging. Heavy in terms of complexity. Pick deliberately.</p>

<h2>CQRS (Command Query Responsibility Segregation)</h2>
<p>Often paired with event-driven design. Writes (commands) and reads (queries) take separate paths. Writes go through a strict, validated model. Reads come from optimized projections built from events. Lets read and write models evolve independently.</p>

<h2>What can go wrong</h2>
<ul>
<li><strong>Eventual consistency confusion.</strong> User just placed an order; refresh; order isn't there yet (still propagating). UI must handle this.</li>
<li><strong>Debugging is harder.</strong> The flow is no longer one stack trace. It's many services reacting to many events. Distributed tracing matters.</li>
<li><strong>Schema drift.</strong> Events outlive code. Consumers must handle old event shapes for years. Use a schema registry.</li>
</ul>

<div class="callout tip">
<strong>The senior take</strong>
Don't make every interaction event-driven. Most calls between services are fine as direct API calls. Save events for cases where decoupling, fan-out, or replay actually pay off. Event-driven everywhere is a recipe for accidental complexity.
</div>

<p>Event-driven design is a powerful pattern for building resilient, loosely coupled systems. Used well, it makes new features easier to add (just subscribe to existing events). Used everywhere, it turns a coherent system into an unstructured pile of events. Apply with judgment.</p>
"""
}
