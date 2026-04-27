"""Observability topics."""

TOPICS = {}

TOPICS["logging-metrics-tracing"] = {
    "summary": "The three pillars of observability are logs, metrics, and traces. Each tells you a different kind of story about what your system is doing. Used together they let you debug things you have never seen before.",
    "keywords": "observability logging metrics tracing distributed tracing OpenTelemetry Prometheus Grafana ELK",
    "body": """
<h2>Why three pillars</h2>
<p>Monitoring tells you when something is wrong. Observability tells you why. The difference matters: monitoring is about predefined questions ("is CPU high?"), observability is about being able to answer questions you did not anticipate ("why did this specific user's checkout fail?"). To get there, you need three different types of data, and each one is good at a different thing.</p>

<div class="diagram">
<svg viewBox="0 0 760 340" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="760" height="340" fill="transparent"/>
  <text x="380" y="30" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">Three Pillars of Observability</text>

  <!-- Logs -->
  <rect x="60" y="70" width="200" height="220" rx="12" fill="rgba(124,92,255,0.1)" stroke="#7c5cff" stroke-width="2"/>
  <text x="160" y="100" text-anchor="middle" fill="#7c5cff" font-size="16" font-weight="700">Logs</text>
  <text x="160" y="125" text-anchor="middle" fill="#e6e8ee" font-size="12">"What happened?"</text>
  <line x1="80" y1="140" x2="240" y2="140" stroke="#3a3f4b"/>
  <text x="160" y="160" text-anchor="middle" fill="#9aa3b2" font-size="11">Discrete events with</text>
  <text x="160" y="176" text-anchor="middle" fill="#9aa3b2" font-size="11">timestamps and context</text>
  <text x="160" y="210" text-anchor="middle" fill="#22d3ee" font-size="11" font-family="JetBrains Mono">2026-04-27T10:00:01</text>
  <text x="160" y="226" text-anchor="middle" fill="#22d3ee" font-size="11" font-family="JetBrains Mono">level=error msg="db</text>
  <text x="160" y="242" text-anchor="middle" fill="#22d3ee" font-size="11" font-family="JetBrains Mono">timeout" user=42</text>
  <text x="160" y="270" text-anchor="middle" fill="#9aa3b2" font-size="11">Best for: debugging</text>

  <!-- Metrics -->
  <rect x="280" y="70" width="200" height="220" rx="12" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="2"/>
  <text x="380" y="100" text-anchor="middle" fill="#22d3ee" font-size="16" font-weight="700">Metrics</text>
  <text x="380" y="125" text-anchor="middle" fill="#e6e8ee" font-size="12">"How often / how much?"</text>
  <line x1="300" y1="140" x2="460" y2="140" stroke="#3a3f4b"/>
  <text x="380" y="160" text-anchor="middle" fill="#9aa3b2" font-size="11">Numeric values over</text>
  <text x="380" y="176" text-anchor="middle" fill="#9aa3b2" font-size="11">time, aggregatable</text>

  <!-- Mini chart -->
  <polyline points="305,250 320,235 335,240 350,225 365,230 380,215 395,220 410,210 425,225 440,215 455,210" fill="none" stroke="#22d3ee" stroke-width="2"/>
  <text x="380" y="270" text-anchor="middle" fill="#9aa3b2" font-size="11">Best for: dashboards</text>

  <!-- Traces -->
  <rect x="500" y="70" width="200" height="220" rx="12" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
  <text x="600" y="100" text-anchor="middle" fill="#22c55e" font-size="16" font-weight="700">Traces</text>
  <text x="600" y="125" text-anchor="middle" fill="#e6e8ee" font-size="12">"How did a request flow?"</text>
  <line x1="520" y1="140" x2="680" y2="140" stroke="#3a3f4b"/>
  <text x="600" y="160" text-anchor="middle" fill="#9aa3b2" font-size="11">End-to-end path of</text>
  <text x="600" y="176" text-anchor="middle" fill="#9aa3b2" font-size="11">one request across services</text>

  <!-- Mini gantt -->
  <rect x="520" y="200" width="160" height="8" fill="#22c55e"/>
  <rect x="535" y="215" width="100" height="8" fill="#22d3ee"/>
  <rect x="545" y="230" width="60" height="8" fill="#7c5cff"/>
  <rect x="635" y="230" width="35" height="8" fill="#fbbf24"/>
  <text x="600" y="270" text-anchor="middle" fill="#9aa3b2" font-size="11">Best for: latency hunts</text>
</svg>
</div>

<h2>Logs</h2>
<p>Logs are timestamped events. Plain text traditionally, structured JSON ideally. They tell you what happened, when, and to whom. The shift to structured logs was huge — instead of grepping unstructured strings, you can query <code>level=error AND user_id=42</code> like a database.</p>

<p>Best practices: log at boundaries (request in, request out, external call in, external call out), include request IDs so you can correlate across services, never log secrets, sample high-volume logs. Tools: ELK stack (Elasticsearch + Logstash + Kibana), Loki, Datadog, Splunk.</p>

<h2>Metrics</h2>
<p>Metrics are numeric measurements over time. Counters (total requests), gauges (current memory), histograms (request latency distribution). They are cheap to store at scale because they are aggregated. You typically have one number per metric per time bucket per dimension, not one entry per event.</p>

<p>The four golden signals from the SRE book: latency, traffic, errors, saturation. If you only track four things, track these. Tools: Prometheus, Graphite, InfluxDB, Datadog. Visualization: Grafana is the de facto standard.</p>

<h2>Traces</h2>
<p>A trace follows a single request as it travels through your system. Each step (a span) has a start time, an end time, and a parent. Visualize as a flame graph or gantt and you can see exactly where time is spent.</p>

<p>The reason traces matter so much in microservices: a slow request might involve 20 services. Logs and metrics tell you something is slow, but only traces tell you which hop is the bottleneck. The standard now is OpenTelemetry — vendor-neutral SDKs that emit traces in a common format. Backends include Jaeger, Zipkin, Honeycomb, Datadog APM, Tempo.</p>

<h2>How they work together</h2>
<p>You see a metric spike in error rate. You drill down to the affected service. You pull traces for failed requests during that window. You see the failures cluster in one downstream call. You pull logs for that specific call and see a database timeout. Three pillars, one investigation. Without all three, you would either know something is broken without knowing what (only metrics), drown in irrelevant data (only logs), or have no aggregated view at all (only traces).</p>

<div class="callout">
<strong>Always include a correlation ID:</strong> Generate a request ID at the edge, propagate it through every service via a header (often <code>X-Request-Id</code> or W3C trace-context), and include it in every log line. This single habit makes debugging cross-service problems a hundred times easier.
</div>
""",
}

TOPICS["monitoring-alerting"] = {
    "summary": "Monitoring is watching what matters. Alerting is being woken up when something is actually broken. Doing both well requires picking the right signals and tuning aggressively to avoid alert fatigue.",
    "keywords": "monitoring alerting SLO error budget pager alert fatigue golden signals dashboards",
    "body": """
<h2>Monitoring vs alerting</h2>
<p>Monitoring is the continuous collection and visualization of system signals. Alerting is the subset of monitoring rules that produce a notification (page, email, Slack ping) when something crosses a threshold. Every alert should be tied to a metric you are monitoring, but most monitored metrics will not produce alerts. Dashboards are for humans actively investigating. Alerts are for telling humans there is something to investigate.</p>

<h2>The four golden signals</h2>
<p>Adopted widely from Google's SRE book. If you have nothing else, monitor these four for every user-facing service.</p>

<table>
<thead><tr><th>Signal</th><th>What it tells you</th><th>Example metric</th></tr></thead>
<tbody>
<tr><td>Latency</td><td>How long requests take</td><td>p50, p95, p99 response time</td></tr>
<tr><td>Traffic</td><td>How much demand</td><td>requests per second</td></tr>
<tr><td>Errors</td><td>Failure rate</td><td>5xx rate, error rate per endpoint</td></tr>
<tr><td>Saturation</td><td>How full your resources are</td><td>CPU, memory, disk, connection pool usage</td></tr>
</tbody>
</table>

<p>Note that "average" latency is mostly useless. Always look at percentiles. p99 latency tells you the experience of your worst-served 1 percent of users, which is often where outages start.</p>

<h2>Symptom-based alerting</h2>
<p>The cardinal rule: alert on symptoms users feel, not on causes you imagine. If you alert on "CPU is 90 percent", you might page in the middle of the night for something that is not actually a problem (some workloads are CPU-saturated by design). If you alert on "p99 latency exceeded SLO" or "error rate is climbing", you only page when users are actually being hurt.</p>

<p>The exception: leading indicators that always precede user impact. "Disk will be full in 4 hours" is fine to alert on even if no user has noticed yet, because by the time they notice, it is too late.</p>

<div class="diagram">
<svg viewBox="0 0 760 340" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="760" height="340" fill="transparent"/>
  <text x="380" y="30" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">Alert Severity Pyramid</text>

  <!-- Pyramid -->
  <polygon points="380,70 480,140 280,140" fill="rgba(239,68,68,0.15)" stroke="#ef4444" stroke-width="2"/>
  <text x="380" y="115" text-anchor="middle" fill="#ef4444" font-size="14" font-weight="700">Page</text>
  <text x="380" y="132" text-anchor="middle" fill="#9aa3b2" font-size="11">Wake someone up</text>

  <polygon points="280,140 480,140 540,210 220,210" fill="rgba(251,191,36,0.15)" stroke="#fbbf24" stroke-width="2"/>
  <text x="380" y="180" text-anchor="middle" fill="#fbbf24" font-size="14" font-weight="700">Ticket</text>
  <text x="380" y="200" text-anchor="middle" fill="#9aa3b2" font-size="11">Look at it during business hours</text>

  <polygon points="220,210 540,210 620,290 140,290" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="2"/>
  <text x="380" y="250" text-anchor="middle" fill="#22d3ee" font-size="14" font-weight="700">Dashboard / Log</text>
  <text x="380" y="272" text-anchor="middle" fill="#9aa3b2" font-size="11">Check during investigation</text>

  <text x="60" y="160" fill="#ef4444" font-size="12" font-weight="600">High urgency</text>
  <text x="60" y="178" fill="#9aa3b2" font-size="11">User impact now</text>

  <text x="630" y="290" fill="#22d3ee" font-size="12" font-weight="600">Low urgency</text>
  <text x="630" y="308" fill="#9aa3b2" font-size="11">Context only</text>
</svg>
</div>

<h2>Tuning to avoid alert fatigue</h2>
<p>The biggest failure mode of an alerting system is too many alerts. When the on-call gets paged 30 times a night, they stop reading them. They stop investigating. The boy-who-cried-wolf effect kicks in and the one alert that actually mattered gets ignored.</p>

<p>Rules I have seen work in practice. Every page must be actionable — if the on-call can not do anything about it, it is not a page. Every page must have a runbook — link a doc that says what to check, what to do. Track noise — count alerts per week, retro the ones that did not require action, tune them out. Use multi-window alerts — fire only if the condition holds for at least N minutes, to ignore brief spikes.</p>

<h2>SLOs and error budgets</h2>
<p>An SLO (Service Level Objective) is your internal availability or performance goal. Say 99.9 percent of requests succeed in under 200 ms. The error budget is the inverse: 0.1 percent of requests can fail or be slow. If you are well within budget, you can ship risky features. If you have burned through it, you stop and focus on stability. This frames alerting nicely: you do not alert on "any error", you alert on "burning the error budget too fast".</p>

<h2>The on-call rotation</h2>
<p>Production systems need someone to respond when things break. A healthy rotation has at least 5 people so each person is on call about a week per month. Hand-offs include reading recent alerts and ongoing issues. The post-incident review is mandatory, blameless, and produces concrete action items. Burnout from on-call is a real cost; if your rotation is breaking people, you have an alerting problem to fix, not a tougher engineer to hire.</p>

<div class="callout">
<strong>If I had to give one rule:</strong> the only thing that should ever page a human is "users are being hurt and only a human can fix it". Anything else is a ticket, a dashboard, or an automated remediation. Protect the on-call's sleep like it is sacred, because it is.
</div>
""",
}
