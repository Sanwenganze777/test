# Local Dev Stack

## Quick start

# 1. Generate self-signed TLS certificate
./gen-certs.sh

# 2. Start all services
docker compose up -d

# 3. Check health
docker compose ps

# 4. Test via HTTPS
curl -k https://localhost/
curl -k https://localhost/health

# 5. Stop
docker compose down


## Services

| Service    | Port | Purpose            |
|------------|------|--------------------|
| Nginx      | 443  | Reverse proxy, TLS |
| Backend    | 8080 | Python HTTP server |
| PostgreSQL | 5432 | Database           |
| Redis      | 6379 | Session cache      |

## Configuration

Edit `.env` to change passwords. Nginx rate limit: 10 req/s per IP, body limit: 10 MB.
