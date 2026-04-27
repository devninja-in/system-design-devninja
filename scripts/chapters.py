"""
Chapter and topic metadata. Content lives in scripts/content/<chapter>.py
Each topic dict has: slug, title, summary, content (HTML).
"""

CHAPTERS = [
    {
        "num": "01",
        "slug": "foundations",
        "title": "Foundations",
        "intro": "The mental model and vocabulary of system design. Start here.",
        "topics": [
            "what-is-system-design",
            "functional-non-functional-requirements",
            "back-of-envelope-estimation",
            "cap-theorem",
            "acid-vs-base",
        ],
    },
    {
        "num": "02",
        "slug": "networking",
        "title": "Networking and Communication",
        "intro": "How services talk to each other over the wire.",
        "topics": [
            "client-server-model",
            "http-https",
            "rest-api-design",
            "grpc-graphql",
            "websockets-realtime",
        ],
    },
    {
        "num": "03",
        "slug": "databases",
        "title": "Databases",
        "intro": "Where the data lives. SQL, NoSQL, indexes, sharding, replication.",
        "topics": [
            "sql-vs-nosql",
            "database-indexing",
            "database-sharding",
            "database-replication",
            "consistent-hashing",
            "normalization-denormalization",
        ],
    },
    {
        "num": "04",
        "slug": "scaling",
        "title": "Scaling Systems",
        "intro": "Vertical, horizontal, load balancers, CDNs, reverse proxies.",
        "topics": [
            "horizontal-vertical-scaling",
            "load-balancing",
            "reverse-proxy",
            "cdn",
        ],
    },
    {
        "num": "05",
        "slug": "caching",
        "title": "Caching",
        "intro": "How to make things fast by not doing them.",
        "topics": [
            "caching-strategies",
            "cache-eviction-policies",
            "distributed-caching",
        ],
    },
    {
        "num": "06",
        "slug": "messaging",
        "title": "Async and Messaging",
        "intro": "Decouple services with queues, pub/sub, event streams.",
        "topics": [
            "message-queues",
            "pub-sub-kafka",
            "event-driven-architecture",
        ],
    },
    {
        "num": "07",
        "slug": "microservices",
        "title": "Microservices and Architecture",
        "intro": "Splitting big apps into independently deployable services.",
        "topics": [
            "monolith-vs-microservices",
            "api-gateway",
            "service-discovery",
            "circuit-breaker",
            "saga-pattern",
        ],
    },
    {
        "num": "08",
        "slug": "reliability",
        "title": "Reliability and Performance",
        "intro": "Surviving failure. Throttling, retries, idempotency, HA.",
        "topics": [
            "high-availability",
            "rate-limiting",
            "idempotency",
            "retries-backoff",
        ],
    },
    {
        "num": "09",
        "slug": "security",
        "title": "Security",
        "intro": "Authentication, authorization, OAuth, JWT, API security.",
        "topics": [
            "auth-vs-authz",
            "oauth-jwt",
            "api-security",
        ],
    },
    {
        "num": "10",
        "slug": "observability",
        "title": "Observability",
        "intro": "Logs, metrics, traces. You can not fix what you can not see.",
        "topics": [
            "logging-metrics-tracing",
            "monitoring-alerting",
        ],
    },
    {
        "num": "11",
        "slug": "case-studies",
        "title": "Case Studies and Interview Designs",
        "intro": "Apply everything. Walk through real system design problems end to end.",
        "topics": [
            "design-url-shortener",
            "design-twitter-feed",
            "design-rate-limiter",
            "design-whatsapp",
            "design-youtube",
            "design-uber",
            "design-notification-system",
        ],
    },
]


def all_topic_slugs():
    out = []
    for c in CHAPTERS:
        for t in c["topics"]:
            out.append((c, t))
    return out


def chapter_for(slug):
    for c in CHAPTERS:
        if slug in c["topics"]:
            return c
    return None


# Display titles for slugs (used in nav/breadcrumbs/search)
TOPIC_TITLES = {
    "what-is-system-design": "What is System Design?",
    "functional-non-functional-requirements": "Functional vs Non-Functional Requirements",
    "back-of-envelope-estimation": "Back-of-the-Envelope Estimation",
    "cap-theorem": "CAP Theorem",
    "acid-vs-base": "ACID vs BASE",
    "client-server-model": "Client-Server Model",
    "http-https": "HTTP and HTTPS",
    "rest-api-design": "REST API Design",
    "grpc-graphql": "gRPC and GraphQL",
    "websockets-realtime": "WebSockets and Real-Time Communication",
    "sql-vs-nosql": "SQL vs NoSQL",
    "database-indexing": "Database Indexing",
    "database-sharding": "Database Sharding",
    "database-replication": "Database Replication",
    "consistent-hashing": "Consistent Hashing",
    "normalization-denormalization": "Normalization and Denormalization",
    "horizontal-vertical-scaling": "Horizontal vs Vertical Scaling",
    "load-balancing": "Load Balancing",
    "reverse-proxy": "Reverse Proxy and Forward Proxy",
    "cdn": "Content Delivery Networks (CDN)",
    "caching-strategies": "Caching Strategies",
    "cache-eviction-policies": "Cache Eviction Policies",
    "distributed-caching": "Distributed Caching",
    "message-queues": "Message Queues",
    "pub-sub-kafka": "Pub/Sub and Kafka",
    "event-driven-architecture": "Event-Driven Architecture",
    "monolith-vs-microservices": "Monolith vs Microservices",
    "api-gateway": "API Gateway",
    "service-discovery": "Service Discovery",
    "circuit-breaker": "Circuit Breaker Pattern",
    "saga-pattern": "Saga Pattern",
    "high-availability": "High Availability",
    "rate-limiting": "Rate Limiting",
    "idempotency": "Idempotency",
    "retries-backoff": "Retries and Exponential Backoff",
    "auth-vs-authz": "Authentication vs Authorization",
    "oauth-jwt": "OAuth 2.0 and JWT",
    "api-security": "API Security",
    "logging-metrics-tracing": "Logging, Metrics, and Tracing",
    "monitoring-alerting": "Monitoring and Alerting",
    "design-url-shortener": "Design a URL Shortener",
    "design-twitter-feed": "Design a Twitter-like News Feed",
    "design-rate-limiter": "Design a Distributed Rate Limiter",
    "design-whatsapp": "Design WhatsApp / Messaging Service",
    "design-youtube": "Design YouTube / Video Streaming",
    "design-uber": "Design Uber / Ride Sharing",
    "design-notification-system": "Design a Notification System",
}
