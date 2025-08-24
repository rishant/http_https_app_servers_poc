🔑 Generate Self-Signed Certificates (for local testing)

Run this command to generate SSL certificates:

```
cmd:\> mkdir certs

cmd:\> openssl req -nodes -new -x509 -keyout certs/server.key -out certs/server.crt
```

👉 **In production, you would terminate SSL at a reverse proxy like NGINX, Apache, or a Load Balancer (only one HTTPS server exposed). But for development, this dual server approach works perfectly.**


## Production Best Practice:

In production, the best practice is NOT to run both servers inside Express.
Instead:

 - Run Express only on HTTP (say localhost:3000).

 - Use a reverse proxy/load balancer (NGINX, Apache, HAProxy, Traefik, AWS ELB, etc.) to:

    -   Terminate HTTPS (handle certificates, TLS).

    -   Forward requests to your Express app over HTTP.

    -   Optionally redirect all HTTP → HTTPS if you don’t need both.


✅ Benefits:

-   Centralized certificate management.

-   Easier scaling & load balancing.

-   Better performance/security.

-   Cleaner Express app (only handles business logic).


---
Example with NGINX (proxying HTTPS to Express on HTTP):

```nginx
server {
    listen 80;
    server_name example.com;
    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl;
    server_name example.com;

    ssl_certificate /path/to/certs/server.crt;
    ssl_certificate_key /path/to/certs/server.key;

    location / {
        proxy_pass http://localhost:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_http_version 1.1;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Upgrade $http_upgrade;
        proxy_cache_bypass $http_upgrade;
    }
}
```

```bash
    python -m venv .venv
    source .venv/Scripts/activate
    pip install fastapi
    pip list
    pip freeze > requurement.txt
```

5️⃣ Run the App
```python
    python server.py
```
You’ll see logs for both HTTP and HTTPS servers.


6️⃣ Test
```
    Open browser:
    👉 http://localhost:8080
    (HTTP)

    👉 https://localhost:8443
    (HTTPS — browser may show warning because it’s self-signed cert)

    API docs available at:
    👉 http://localhost:8080/docs
    👉 https://localhost:8443/docs
```