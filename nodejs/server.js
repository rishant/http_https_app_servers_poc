// server.js
const express = require("express");
const http = require("http");
const https = require("https");
const fs = require("fs");
const path = require("path");

const app = express();

// Sample route
app.get("/", (req, res) => {
  res.send("Hello! This app runs on both HTTP and HTTPS 🚀");
});

// SSL certificate & key (use self-signed for local dev)
const sslOptions = {
  key: fs.readFileSync(path.join(__dirname, "certs", "server.key")),
  cert: fs.readFileSync(path.join(__dirname, "certs", "server.crt")),
};

// Create HTTP Server
const httpPort = 8080;
http.createServer(app).listen(httpPort, () => {
  console.log(`✅ HTTP Server running at http://localhost:${httpPort}`);
});

// Create HTTPS Server
const httpsPort = 8443;
https.createServer(sslOptions, app).listen(httpsPort, () => {
  console.log(`✅ HTTPS Server running at https://localhost:${httpsPort}`);
});
