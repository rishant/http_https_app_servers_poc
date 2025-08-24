import uvicorn
import asyncio
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello from HTTP & HTTPS 🚀"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/status")
def status_check():
    return {"status": "running"}


async def main():
    # Run HTTP server
    config_http = uvicorn.Config(
        app, 
        host="0.0.0.0", 
        port=8080, 
        log_level="info"
    )
    server_http = uvicorn.Server(config_http)

    # Run HTTPS server
    config_https = uvicorn.Config(
        app,
        host="0.0.0.0",
        port=8443,
        log_level="info",
        ssl_keyfile="certs/server.key",
        ssl_certfile="certs/server.crt",
    )
    server_https = uvicorn.Server(config_https)

    # Start both servers concurrently
    await asyncio.gather(
        server_http.serve(),
        server_https.serve(),
    )

if __name__ == "__main__":
    asyncio.run(main())
