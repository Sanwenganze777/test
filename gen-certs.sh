#!/usr/bin/env bash
set -euo pipefail

CERTS_DIR="${1:-certs}"
mkdir -p "$CERTS_DIR"

openssl req -x509 -nodes -days 3650 -newkey rsa:2048 \
    -keyout "$CERTS_DIR/server.key" \
    -out "$CERTS_DIR/server.crt" \
    -subj "/C=RU/ST=Moscow/L=Moscow/O=Dev/CN=localhost" \
    -addext "subjectAltName=DNS:localhost,IP:127.0.0.1"

chmod 600 "$CERTS_DIR/server.key"
echo "Self-signed certs generated in $CERTS_DIR/"
