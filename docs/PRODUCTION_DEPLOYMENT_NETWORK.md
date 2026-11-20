# Production deployment: network boundary and TLS proxy

This guide complements `docker-compose.production.yml`. The production overlay intentionally publishes only the frontend on `127.0.0.1:3000`; MySQL, Redis, Kafka and the backend API have no host-published ports. The frontend container serves HTTP internally, so a host-managed reverse proxy must terminate public TLS.

## Required topology

```text
Internet
   | HTTPS :443 (HTTP :80 redirects to HTTPS)
   v
Host Nginx / managed TLS proxy
   | HTTP to 127.0.0.1:3000 only
   v
Codivara frontend container
   | frontend-backend network
   v
Codivara backend API
   | backend-data network (internal: true)
   +--> MySQL
   +--> Redis
   +--> Kafka

The frontend is not attached to backend-data and cannot directly address data services.
```

Do not publish port 3000 on a public interface. Do not add host port mappings for Redis, Kafka, MySQL or the backend to the production overlay. The base Compose file is for local development and intentionally retains its development mappings.

## Host Nginx example

1. Point the public DNS A/AAAA records for the application hostname to the deployment host.
2. Obtain and install a valid certificate and private key using the host's certificate-management process. Never commit certificates or private keys.
3. Copy `deploy/nginx/codivara.conf.example` into the host Nginx site configuration, replace `codivara.example.com` and certificate paths, and verify that the certificate paths are readable by Nginx.
4. Validate and reload Nginx (`nginx -t`, then the host's normal reload command).
5. Configure the host firewall/security group to allow inbound TCP 80 and 443 only as required. Do not expose Docker daemon, database, Redis, Kafka, backend or port 3000 publicly.
6. Confirm HTTP redirects to HTTPS, the browser receives a valid certificate, and the application/API work through the public hostname.

The example pins the upstream `Host` and `X-Forwarded-Host` to the configured Nginx `server_name`, including the HTTP-to-HTTPS redirect target, so an arbitrary client-supplied Host header is not reflected into redirects or backend requests. It also deliberately overwrites `X-Forwarded-For` and `X-Forwarded-Proto` at the public trust boundary rather than trusting values supplied by an Internet client. The frontend Nginx configuration preserves the upstream `X-Forwarded-Proto` value when forwarding `/api/` to the backend. Do not put an untrusted proxy in front of this host without revisiting the trusted-proxy chain.

HSTS is included in the example with a one-year max-age. Enable it only after HTTPS is confirmed and only if the hostname will remain HTTPS-only. `includeSubDomains` and preload are intentionally omitted because they impose broader domain-wide commitments.

## Start the production Compose stack

Use Docker Compose v2.24 or newer because the overlay uses `!reset` merge tags. Supply the required production variables through the deployment environment or secret manager; do not add defaults or commit secret values. The overlay requires `DB_PASSWORD`, `MYSQL_ROOT_PASSWORD`, `JWT_SECRET`, `ADMIN_EMAIL`, `ADMIN_PASSWORD` and `CORS_ALLOWED_ORIGINS`.

```bash
docker compose -f docker-compose.yml -f docker-compose.production.yml config --quiet
docker compose -f docker-compose.yml -f docker-compose.production.yml up --build -d
```

Before starting, inspect the rendered configuration locally in the secured deployment environment and verify that only `127.0.0.1:3000:80` is published. CI runs the rendered-model policy validator, but CI output is not a substitute for checking the exact deployment environment and firewall.

For routine shutdown, use `docker compose -f docker-compose.yml -f docker-compose.production.yml down` only when appropriate. Never use `down -v`; persistent database volumes and migration history must be preserved.

## Release checks still required

- Actual production host Nginx syntax validation and TLS handshake/certificate-chain verification.
- External network scan proving only intended public ports are reachable.
- Browser verification of HTTPS, redirects, security headers, login and API requests.
- Live Docker Compose rendering/startup and service health in the target environment.
- Independent operational review of DNS, firewall, certificate renewal, backups, monitoring and incident response.

A sample config and static validators do not establish that the deployment is secure. Keep the public runner and judge disabled and all 540 learning records DRAFT / NOT_PUBLISHED until their separate approval gates pass.
