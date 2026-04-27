"""Security topics."""

TOPICS = {}

TOPICS["auth-vs-authz"] = {
    "summary": "Authentication is who you are. Authorization is what you can do. Confusing them is one of the most common security bugs in real systems, so let's nail the difference and how each is implemented.",
    "keywords": "authentication authorization authn authz identity permissions roles RBAC ABAC",
    "body": """
<h2>Two questions, often confused</h2>
<p>Authentication answers "who are you?". Authorization answers "are you allowed to do this?". They sound similar and people abbreviate them as authn and authz, which makes the confusion worse. Most security incidents I have seen come from a system that authenticates correctly but authorizes incorrectly. The user proves they are user 42, then the system happily lets user 42 read user 100's data because it forgot to check ownership.</p>

<p>The mental model: at the front door, a bouncer checks your ID. That is authentication. Inside the club, a server checks if your wristband says VIP before letting you upstairs. That is authorization. You can be authenticated but unauthorized. You can not be authorized without first being authenticated (usually).</p>

<div class="diagram">
<svg viewBox="0 0 760 360" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="760" height="360" fill="transparent"/>
  <text x="380" y="30" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">Authentication vs Authorization</text>

  <!-- User -->
  <circle cx="80" cy="180" r="30" fill="rgba(124,92,255,0.15)" stroke="#7c5cff" stroke-width="2"/>
  <text x="80" y="186" text-anchor="middle" fill="#e6e8ee" font-size="13">User</text>

  <!-- Auth (login) -->
  <rect x="180" y="120" width="180" height="120" rx="10" fill="rgba(34,211,238,0.1)" stroke="#22d3ee" stroke-width="2"/>
  <text x="270" y="150" text-anchor="middle" fill="#22d3ee" font-size="14" font-weight="700">Authentication</text>
  <text x="270" y="175" text-anchor="middle" fill="#e6e8ee" font-size="12">"Who are you?"</text>
  <text x="270" y="195" text-anchor="middle" fill="#9aa3b2" font-size="11">Password</text>
  <text x="270" y="212" text-anchor="middle" fill="#9aa3b2" font-size="11">OAuth / SSO</text>
  <text x="270" y="229" text-anchor="middle" fill="#9aa3b2" font-size="11">MFA</text>

  <!-- Arrow -->
  <path d="M 110 180 L 180 180" stroke="#22d3ee" stroke-width="2"/>
  <polygon points="180,180 172,176 172,184" fill="#22d3ee"/>

  <!-- Token -->
  <rect x="380" y="160" width="100" height="40" rx="6" fill="rgba(251,191,36,0.1)" stroke="#fbbf24" stroke-width="2"/>
  <text x="430" y="184" text-anchor="middle" fill="#fbbf24" font-size="13" font-weight="600">JWT/Session</text>

  <path d="M 360 180 L 380 180" stroke="#fbbf24" stroke-width="2"/>
  <polygon points="380,180 372,176 372,184" fill="#fbbf24"/>

  <!-- Authz -->
  <rect x="500" y="120" width="220" height="120" rx="10" fill="rgba(34,197,94,0.1)" stroke="#22c55e" stroke-width="2"/>
  <text x="610" y="150" text-anchor="middle" fill="#22c55e" font-size="14" font-weight="700">Authorization</text>
  <text x="610" y="175" text-anchor="middle" fill="#e6e8ee" font-size="12">"Are you allowed to do this?"</text>
  <text x="610" y="195" text-anchor="middle" fill="#9aa3b2" font-size="11">Roles (RBAC)</text>
  <text x="610" y="212" text-anchor="middle" fill="#9aa3b2" font-size="11">Attributes (ABAC)</text>
  <text x="610" y="229" text-anchor="middle" fill="#9aa3b2" font-size="11">Resource ownership</text>

  <path d="M 480 180 L 500 180" stroke="#22c55e" stroke-width="2"/>
  <polygon points="500,180 492,176 492,184" fill="#22c55e"/>

  <text x="380" y="310" text-anchor="middle" fill="#9aa3b2" font-size="12">Authentication happens once at login. Authorization happens on every request.</text>
</svg>
</div>

<h2>How authentication works</h2>
<p>The user proves identity by presenting one or more of: something they know (password, PIN), something they have (phone, hardware key), something they are (fingerprint, face). Multi-factor authentication combines at least two. The classic flow is: user submits credentials to the auth server, server verifies, server issues a token (session cookie or JWT), client sends the token on subsequent requests.</p>

<p>Passwords should never be stored in plain text. Hash them with a slow function like bcrypt, scrypt, or argon2, with a per-user salt. Never roll your own. Use a vetted library.</p>

<h2>How authorization works</h2>
<p>Two main models you will encounter.</p>

<h3>RBAC (Role-Based Access Control)</h3>
<p>Users are assigned roles like "admin", "editor", "viewer". Each role has a set of permissions. Easy to reason about, easy to audit, scales well to organizations. The downside is roles tend to multiply ("editor", "editor-with-publishing", "editor-but-not-finance") until you have hundreds of them.</p>

<h3>ABAC (Attribute-Based Access Control)</h3>
<p>Decisions are made based on attributes of the user, the resource, and the environment. "User can edit document if document.owner_id equals user.id and user.department equals document.department and current_time is during business hours." More flexible but harder to reason about.</p>

<p>Most real systems combine both. Roles for coarse-grained access, attribute checks for ownership and context.</p>

<h2>The most common security bug</h2>
<p>IDOR. Insecure Direct Object Reference. The endpoint <code>GET /api/orders/12345</code> authenticates the user but forgets to check that order 12345 actually belongs to them. Now anyone with a valid login can read anyone else's data by changing the URL. The fix is simple but easy to forget: every read or write of a resource needs to verify the requesting user owns it (or has a role that grants cross-user access).</p>

<div class="callout">
<strong>Always-on rule:</strong> Treat authorization as a per-request check, not a "they logged in so they are good" check. The token tells you who they are. Every endpoint must independently verify what they are allowed to do with the specific resource being touched.
</div>
""",
}

TOPICS["oauth-jwt"] = {
    "summary": "OAuth 2.0 lets one app access another on behalf of a user without sharing passwords. JWT is a self-contained token format. They are often used together but solve different problems. Let's cut through the confusion.",
    "keywords": "OAuth OAuth2 JWT json web token authorization code flow access token refresh token bearer",
    "body": """
<h2>What problem OAuth solves</h2>
<p>You install an app that wants to read your Google contacts. The wrong way is to type your Google password into the app. Now the app has full access to your email, your photos, your everything, forever. The right way is OAuth. The app redirects you to Google, you log in with Google directly, you grant specific permissions ("read contacts only"), and Google hands the app a token that only works for that one purpose.</p>

<p>OAuth 2.0 is the standard for delegated authorization. The pattern is everywhere: "Sign in with Google", "Connect your Slack", "Authorize Stripe", any third-party integration on the modern web.</p>

<h2>The four roles</h2>
<ul>
<li><strong>Resource Owner:</strong> the user who owns the data.</li>
<li><strong>Client:</strong> the app that wants access.</li>
<li><strong>Authorization Server:</strong> issues tokens after the user consents (Google, Auth0, Okta).</li>
<li><strong>Resource Server:</strong> hosts the protected data and accepts tokens (Google's contacts API).</li>
</ul>

<h2>The Authorization Code flow</h2>
<p>This is the main flow you should know. It is what every web app uses.</p>

<div class="diagram">
<svg viewBox="0 0 800 420" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="800" height="420" fill="transparent"/>
  <text x="400" y="28" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">OAuth 2.0 Authorization Code Flow</text>

  <!-- Lanes -->
  <g font-family="Inter,sans-serif" font-weight="600" font-size="13">
    <text x="80" y="70" text-anchor="middle" fill="#7c5cff">User</text>
    <text x="280" y="70" text-anchor="middle" fill="#22d3ee">App (Client)</text>
    <text x="500" y="70" text-anchor="middle" fill="#fbbf24">Auth Server</text>
    <text x="720" y="70" text-anchor="middle" fill="#22c55e">Resource Server</text>
  </g>

  <!-- Vertical lines -->
  <line x1="80" y1="80" x2="80" y2="380" stroke="#3a3f4b" stroke-dasharray="3,3"/>
  <line x1="280" y1="80" x2="280" y2="380" stroke="#3a3f4b" stroke-dasharray="3,3"/>
  <line x1="500" y1="80" x2="500" y2="380" stroke="#3a3f4b" stroke-dasharray="3,3"/>
  <line x1="720" y1="80" x2="720" y2="380" stroke="#3a3f4b" stroke-dasharray="3,3"/>

  <!-- Step 1: click connect -->
  <path d="M 80 110 L 280 110" stroke="#7c5cff" stroke-width="2"/>
  <polygon points="280,110 272,106 272,114" fill="#7c5cff"/>
  <text x="180" y="105" text-anchor="middle" fill="#9aa3b2" font-size="11">1. Click "Connect Google"</text>

  <!-- Step 2: redirect -->
  <path d="M 280 145 L 500 145" stroke="#22d3ee" stroke-width="2"/>
  <polygon points="500,145 492,141 492,149" fill="#22d3ee"/>
  <text x="390" y="140" text-anchor="middle" fill="#9aa3b2" font-size="11">2. Redirect with client_id, scope</text>

  <!-- Step 3: user logs in + consent -->
  <path d="M 500 180 L 80 180" stroke="#fbbf24" stroke-width="2"/>
  <polygon points="80,180 88,176 88,184" fill="#fbbf24"/>
  <text x="290" y="175" text-anchor="middle" fill="#9aa3b2" font-size="11">3. Login + consent screen</text>

  <!-- Step 4: redirect with code -->
  <path d="M 80 215 L 280 215" stroke="#7c5cff" stroke-width="2"/>
  <polygon points="280,215 272,211 272,219" fill="#7c5cff"/>
  <text x="180" y="210" text-anchor="middle" fill="#9aa3b2" font-size="11">4. Redirect to app with ?code=xyz</text>

  <!-- Step 5: exchange code -->
  <path d="M 280 250 L 500 250" stroke="#22d3ee" stroke-width="2"/>
  <polygon points="500,250 492,246 492,254" fill="#22d3ee"/>
  <text x="390" y="245" text-anchor="middle" fill="#9aa3b2" font-size="11">5. POST code + client_secret</text>

  <!-- Step 6: tokens -->
  <path d="M 500 285 L 280 285" stroke="#fbbf24" stroke-width="2"/>
  <polygon points="280,285 288,281 288,289" fill="#fbbf24"/>
  <text x="390" y="280" text-anchor="middle" fill="#9aa3b2" font-size="11">6. Access token + refresh token</text>

  <!-- Step 7: API call -->
  <path d="M 280 320 L 720 320" stroke="#22c55e" stroke-width="2"/>
  <polygon points="720,320 712,316 712,324" fill="#22c55e"/>
  <text x="500" y="315" text-anchor="middle" fill="#9aa3b2" font-size="11">7. GET /api with Authorization: Bearer &lt;token&gt;</text>

  <!-- Step 8: data -->
  <path d="M 720 355 L 280 355" stroke="#22c55e" stroke-width="2"/>
  <polygon points="280,355 288,351 288,359" fill="#22c55e"/>
  <text x="500" y="350" text-anchor="middle" fill="#9aa3b2" font-size="11">8. Data</text>
</svg>
</div>

<p>The reason for the two-step (code first, then exchange for token) is that the code travels through the user's browser where it might be intercepted, but the token never does. The token exchange happens server-to-server with the client_secret, which proves the app is who it says it is.</p>

<h2>Refresh tokens</h2>
<p>Access tokens are short-lived (usually 15 minutes to 1 hour) so that if one leaks, the damage window is small. Refresh tokens are long-lived (days to months) and used only to get new access tokens. Store refresh tokens carefully — they are essentially long-term credentials.</p>

<h2>What is a JWT</h2>
<p>JSON Web Token. A self-contained token format. Three base64-encoded parts separated by dots: header, payload, signature.</p>
<pre><code>eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiI0MiIsImV4cCI6MTcxNDk5OTk5OX0.signature</code></pre>
<p>Decoded payload looks like:</p>
<pre><code>{"sub": "42", "exp": 1714999999, "role": "admin"}</code></pre>
<p>The signature is computed over the header and payload using either a shared secret (HS256) or an asymmetric key pair (RS256). Anyone can read a JWT (it is just base64), but only someone with the signing key can produce a valid one.</p>

<h2>Why JWTs are popular and where they fail</h2>
<p>JWTs are popular because they are stateless. The server does not need to look up a session. It just verifies the signature, reads the claims, and trusts them. This scales horizontally because any server can validate any token.</p>

<p>The downside is revocation. With a session in a database, you can delete it and the user is logged out instantly. With a JWT, the token is valid until it expires, no matter what. The standard mitigations are short expiry plus refresh tokens, or maintaining a denylist of revoked JWTs (which sort of defeats the stateless benefit). For high-security systems, opaque tokens with a database lookup are still the safer choice.</p>

<div class="callout">
<strong>Common mistake:</strong> Storing JWTs in localStorage. They are vulnerable to XSS. Prefer httpOnly secure cookies for browser apps. Even better, follow the BFF (backend-for-frontend) pattern where the JWT lives only on the server and the browser holds an opaque session cookie.
</div>
""",
}

TOPICS["api-security"] = {
    "summary": "API security covers everything from input validation to TLS to rate limiting. We will walk through the threats every API faces and the defenses that handle them, with the OWASP API Top 10 in mind.",
    "keywords": "api security OWASP injection BOLA broken authentication CORS CSRF XSS TLS HTTPS",
    "body": """
<h2>The threat landscape</h2>
<p>OWASP publishes an API Security Top 10. The current list reads like a tour of every breach you have read about. Broken object level authorization. Broken authentication. Excessive data exposure. Resource exhaustion. Server-side request forgery. Improper inventory management. The defenses are well-known, but they require discipline at every endpoint, not just at the edge.</p>

<h2>Defenses you should always have</h2>

<h3>TLS everywhere</h3>
<p>HTTPS for all traffic, public and internal. No exceptions in production. Modern services should reject plain HTTP entirely. HSTS headers force browsers to use HTTPS even if the user types http. mTLS (mutual TLS) for service-to-service is a strong upgrade where both sides verify each other.</p>

<h3>Authentication and authorization on every endpoint</h3>
<p>Every endpoint that touches user data must verify the caller's identity AND verify they are allowed to do this specific action on this specific resource. The IDOR pattern (Insecure Direct Object Reference) is the most common API bug — the endpoint authenticates but forgets to check ownership.</p>

<h3>Input validation</h3>
<p>Trust nothing the client sends. Validate types, lengths, ranges, formats. Use a schema validator (JSON Schema, Zod, Pydantic). Reject anything that does not match. Allowlist over denylist whenever possible.</p>

<h3>Parameterized queries</h3>
<p>SQL injection is still a top vulnerability after 25 years because people still concatenate strings into SQL. Use parameterized queries. Always. Same idea for any other interpreter (NoSQL, shell, LDAP).</p>

<h3>Output encoding</h3>
<p>If your API returns HTML, encode everything that could be an attack. If it returns JSON, set the correct Content-Type so browsers do not sniff and execute it as something else.</p>

<h3>Rate limiting and quotas</h3>
<p>Per-user, per-IP, per-API-key. Stops abuse and resource exhaustion. See the rate limiting topic.</p>

<h3>Security headers</h3>
<p>Modern browsers respect a bunch of HTTP headers that significantly harden your API and the apps that consume it.</p>
<ul>
<li><code>Strict-Transport-Security</code> — force HTTPS</li>
<li><code>Content-Security-Policy</code> — control what scripts can load</li>
<li><code>X-Content-Type-Options: nosniff</code> — block MIME sniffing</li>
<li><code>X-Frame-Options: DENY</code> — block clickjacking</li>
<li><code>Referrer-Policy: no-referrer</code> — control referer leaks</li>
</ul>

<h3>CORS configured carefully</h3>
<p>Cross-Origin Resource Sharing. Decides which web origins can hit your API from a browser. <code>Access-Control-Allow-Origin: *</code> is fine for fully public APIs but disastrous for anything authenticated. Allowlist specific origins.</p>

<h3>Secrets management</h3>
<p>API keys, database passwords, signing keys never go in source code or env files committed to git. Use a vault (AWS Secrets Manager, HashiCorp Vault, Google Secret Manager). Rotate regularly. Never log them.</p>

<div class="diagram">
<svg viewBox="0 0 800 380" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="800" height="380" fill="transparent"/>
  <text x="400" y="28" text-anchor="middle" fill="#e6e8ee" font-size="18" font-weight="700">API Security Layers (Defense in Depth)</text>

  <!-- Concentric layers -->
  <rect x="50" y="60" width="700" height="300" rx="14" fill="rgba(124,92,255,0.08)" stroke="#7c5cff" stroke-width="2"/>
  <text x="400" y="85" text-anchor="middle" fill="#7c5cff" font-size="13" font-weight="700">1. Edge (CDN / WAF)</text>
  <text x="400" y="105" text-anchor="middle" fill="#9aa3b2" font-size="11">DDoS protection · TLS termination · IP filtering · bot detection</text>

  <rect x="100" y="120" width="600" height="220" rx="12" fill="rgba(34,211,238,0.08)" stroke="#22d3ee" stroke-width="2"/>
  <text x="400" y="145" text-anchor="middle" fill="#22d3ee" font-size="13" font-weight="700">2. API Gateway</text>
  <text x="400" y="165" text-anchor="middle" fill="#9aa3b2" font-size="11">Auth · rate limiting · input validation · request logging</text>

  <rect x="160" y="180" width="480" height="140" rx="10" fill="rgba(34,197,94,0.08)" stroke="#22c55e" stroke-width="2"/>
  <text x="400" y="205" text-anchor="middle" fill="#22c55e" font-size="13" font-weight="700">3. Service Layer</text>
  <text x="400" y="225" text-anchor="middle" fill="#9aa3b2" font-size="11">Authorization checks · business rules · output filtering</text>

  <rect x="240" y="240" width="320" height="60" rx="8" fill="rgba(251,191,36,0.08)" stroke="#fbbf24" stroke-width="2"/>
  <text x="400" y="265" text-anchor="middle" fill="#fbbf24" font-size="13" font-weight="700">4. Data Layer</text>
  <text x="400" y="285" text-anchor="middle" fill="#9aa3b2" font-size="11">Parameterized queries · encryption at rest · least privilege</text>
</svg>
</div>

<h2>Logging and monitoring</h2>
<p>Log every authentication attempt (success and failure). Log every authorization decision. Log unusual patterns: a user ID accessing thousands of records, an API key suddenly seeing 100x normal traffic, requests from a new country. Without monitoring, breaches go undetected for months. The average is something like 200 days. Better logging cuts that to days.</p>

<h2>The mindset</h2>
<p>Security is not a feature you bolt on at the end. It has to be a default in the way you build. Every new endpoint is a new attack surface. The cheapest time to fix a vulnerability is at design review. The most expensive time is after the breach hits the news.</p>

<div class="callout">
<strong>Threat model your APIs:</strong> For each endpoint, ask "who can call this, what do they get, and what is the worst thing they could do with it?" If you can not answer concisely, you do not understand it well enough to ship it.
</div>
""",
}
