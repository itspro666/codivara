# Production deployment: network boundary and TLS proxy

This guide complements docker-compose.production.yml. The production overlay intentionally publishes only the frontend on 127.0.0.1:3000; MySQL, Redis, Kafka and the backend API have no host-published ports. The frontend container serves HTTP internally, so a host-managed reverse proxy must terminate public TLS.

## Required topology

Internet
  -> HTTPS :443 (HTTP :80 redirects to HTTPS)
  -> Host Nginx / managed TLS proxy
  -> HTTP to 127.0.0.1:3000 only
  -> Codivara frontend container
  -> frontend-backend network
  -> Codivara backend API
  -> backend-data network (internal: true)
  -> MySQL, Redis and Kafka

The frontend is not attached to backend-data and cannot directly address data services. The MySQL healthcheck authenticates with the configured application user and executes `SELECT 1` against the application database; a running MySQL process with rejected credentials is not considered ready.

The frontend image has a Docker healthcheck against its local `/healthz` endpoint; the Docker integration smoke test checks both the HTTP response and the container's reported `healthy` state. The production overlay also applies `no-new-privileges` and drops all Linux capabilities for the backend and frontend containers. Both images run as non-root users. The backend image launches the JVM with `exec`, allowing Docker's stop signal to reach Spring Boot directly and its configured graceful-shutdown handling to run. The base Compose service allows 40 seconds for backend shutdown, exceeding Spring Boot's default 30-second shutdown-phase timeout; the Docker integration suite stops the backend, requires exit code 0, starts it again, and verifies readiness and unchanged Flyway history. The database and message/cache services are intentionally not given the same capability policy because their vendor entrypoints and storage initialization have different runtime requirements; harden those services only with service-specific validation.

Do not publish port 3000 on a public interface. Do not add host port mappings for Redis, Kafka, MySQL or the backend to the production overlay. The base Compose file is for local development and intentionally retains its development mappings.

The current Compose topology is a single-host, single-instance deployment: one MySQL, one Redis, one Kafka broker, one backend container and one frontend container. Health checks and restart policies improve detection/restart behavior but do not provide high availability, failover, replicated storage or host-level disaster recovery. If the service's approved availability objectives require those properties, use managed/clustered data services and a multi-instance application/orchestration platform before production launch. Do not describe this Compose topology as highly available.

## Host Nginx example

1. Point the public DNS A/AAAA records for the application hostname to the deployment host.
2. Obtain and install a valid certificate and private key using the host's certificate-management process. Never commit certificates or private keys.
3. Install deploy/nginx/codivara-rate-limits.conf.example as /etc/nginx/conf.d/codivara-rate-limits.conf (or an equivalent file included inside the Nginx http {} context). The limit_req_zone directives must be loaded at http scope, not inside a server {} block.
4. Copy deploy/nginx/codivara.conf.example into the host Nginx site configuration, replace codivara.example.com and certificate paths, and verify that the certificate paths are readable by Nginx.
5. Validate and reload Nginx (nginx -t, then the host's normal reload command).
6. Configure the host firewall/security group to allow inbound TCP 80 and 443 only as required. Do not expose Docker daemon, database, Redis, Kafka, backend or port 3000 publicly.
7. Confirm HTTP redirects to HTTPS, the browser receives a valid certificate, and the application/API work through the public hostname.

The example applies per-client-IP limits at the public TLS proxy: login uses a 10 requests/minute rate with a burst of 10; registration uses a 1 request/minute rate with a burst of 2. Excess requests receive a JSON 429 response and a Retry-After: 60 header. These limits are deliberately IP-based rather than account-based, so an attacker cannot lock a specific user account simply by targeting that account's email address. Users behind a shared NAT may share a limit; tune only after observing legitimate traffic. Distributed attacks across many IPs still require an upstream WAF/bot-control service and monitoring. This edge configuration is not an application-level limiter and does not protect direct development endpoints.

The example pins the upstream Host and X-Forwarded-Host to the configured Nginx server_name. It deliberately overwrites X-Forwarded-For and X-Forwarded-Proto at the public trust boundary rather than trusting values supplied by an Internet client. The frontend Nginx configuration preserves the upstream X-Forwarded-Proto value when forwarding /api/ to the backend. Do not put an untrusted proxy in front of this host without revisiting the trusted-proxy chain.

HSTS is included in the example with a one-year max-age. Enable it only after HTTPS is confirmed and only if the hostname will remain HTTPS-only. includeSubDomains and preload are intentionally omitted because they impose broader domain-wide commitments.

## Start the production Compose stack

Use Docker Compose v2.24 or newer because the overlay uses !reset merge tags. Supply the required production variables through the deployment environment or secret manager; do not add defaults or commit secret values. The overlay requires DB_PASSWORD, MYSQL_ROOT_PASSWORD, JWT_SECRET, ADMIN_EMAIL, ADMIN_PASSWORD and CORS_ALLOWED_ORIGINS.

Before Compose reads those values, run the repository preflight in the same secured deployment shell after the secret manager has injected the variables:

    python scripts/validate_production_environment.py

The preflight checks required values, minimum lengths, distinct secret values, the production administrator email and explicit HTTPS origins. It reports variable names and policy failures only; it never prints secret contents. A successful preflight does not replace the application's startup guard or the rendered Compose/network checks.

    docker compose -f docker-compose.yml -f docker-compose.production.yml config --quiet
    docker compose -f docker-compose.yml -f docker-compose.production.yml up --build -d

Before starting, inspect the rendered configuration locally in the secured deployment environment and verify that only 127.0.0.1:3000:8080 is published. CI runs the rendered-model policy validator, but CI output is not a substitute for checking the exact deployment environment and firewall.

For routine shutdown, use docker compose -f docker-compose.yml -f docker-compose.production.yml down only when appropriate. Never use down -v; persistent database volumes and migration history must be preserved.

## Release checks still required

- Actual production host Nginx syntax validation and TLS handshake/certificate-chain verification.
- Verify the rate-limit include loads at http scope and exercise login/registration 429 behavior through the real public hostname.
- External network scan proving only intended public ports are reachable.
- Browser verification of HTTPS, redirects, security headers, login and API requests.
- Live Docker Compose rendering/startup and service health in the target environment.
- Independent operational review of DNS, firewall, certificate renewal, backups, monitoring and incident response.

A sample config and static validators do not establish that the deployment is secure. Keep the public runner and judge disabled and all 540 learning records DRAFT / NOT_PUBLISHED until their separate approval gates pass.
