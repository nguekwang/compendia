# Attraction

Cloudflare brings application hosting, data storage, networking, security, and observability into one platform. Its services range from a global DNS lookup to programmable compute and zero trust access controls.

# Motivation

Cloud infrastructure can be difficult to navigate because products are grouped by different jobs: running code, storing data, delivering traffic, protecting users, or measuring activity. A compact map makes it easier to identify which Cloudflare service fits a particular need.

# Goal

Use this overview to recognize Cloudflare's main product areas and the role each service plays. It is a starting point for choosing what to investigate, rather than a detailed setup guide.

# Overview

Cloudflare's platform covers compute, storage, AI, media, domains and delivery, security, zero trust, email, observability, and developer tools. Some products run workloads; others connect users to those workloads, protect them, or help teams understand their behavior.

# Detail

## Compute

| Service | Role |
| --- | --- |
| Workers | Run stateless code |
| Workers Static Assets | Serve files |
| Pages | Host sites |
| Durable Objects | Manage state |
| Containers | Run Docker containers |
| Workflows | Coordinate steps |
| Queues | Hold backlogs |
| Cron Triggers | Run on a schedule |
| Workers for Platforms | Run other people's code |
| Browser Rendering | Render pages in a browser |
| Sandbox SDK | Isolate untrusted code |

## Storage

| Service | Role |
| --- | --- |
| D1 | SQL database |
| KV | Fast reads |
| R2 | Store large files |
| Hyperdrive | Connect to an external database |
| Vectorize | Store and search meaning-based vectors |
| Analytics Engine | Record metrics |
| Pipelines | Process streams |
| R2 Data Catalog | Work with tables in R2 |
| Secrets Store | Store secrets |

## AI

| Service | Role |
| --- | --- |
| Workers AI | Run models |
| AI Gateway | Proxy AI requests |
| AI Search | Retrieve information for RAG |
| Agents SDK | Build agents |

## Media

| Service | Role |
| --- | --- |
| Images | Manage pictures |
| Stream | Host recorded video |
| Realtime | Support live media |

## Domains and delivery

| Service | Role |
| --- | --- |
| Registrar | Manage domain ownership |
| DNS | Look up domain names |
| CDN / Cache | Serve cached copies |
| Load Balancing | Provide failover |
| Argo Smart Routing | Choose network paths |
| Spectrum | Proxy non-web traffic |
| SSL/TLS | Encrypt connections |
| Rules | Configure behavior without code |
| Snippets | Run small pieces of code |

## Security

| Service | Role |
| --- | --- |
| WAF | Block attacks |
| DDoS Protection | Defend against traffic floods |
| Bot Management | Score bot activity |
| Bot Fight Mode | Enable a free bot defense switch |
| Rate Limiting | Cap request rates |
| Turnstile | Protect forms from abuse |
| API Shield | Validate API schemas |
| Page Shield | Monitor client-side scripts |

## Zero Trust

| Service | Role |
| --- | --- |
| Access | Control inbound logins |
| Tunnel | Connect services without open ports |
| Gateway | Filter outbound traffic |
| WARP | Protect and connect devices |
| Browser Isolation | Browse remotely |
| CASB | Review SaaS settings |
| DLP | Prevent data leaks |

## Email

| Service | Role |
| --- | --- |
| Email Routing | Forward email |
| Email Workers | Process email with code |
| Email Security | Detect phishing |

## Observability

| Service | Role |
| --- | --- |
| Web Analytics | Measure visits |
| Zaraz | Manage tags |
| Workers Logs | Inspect errors |

## Tools

| Tool | Role |
| --- | --- |
| Wrangler | Command-line interface |
| Dashboard | Graphical interface |
| API | Programmatic interface |

# Prologue

Start with the job to be done: choose compute to run application logic, storage to keep or process data, delivery to connect users, and security or zero trust controls to protect access. Add observability and the developer tools needed to operate the system.
