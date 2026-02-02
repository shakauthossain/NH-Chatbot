# Nginx Deployment Guide

## 📋 Overview

This project includes nginx reverse proxy configuration for both **production** (with SSL) and **local development** environments.

---

## 🏗️ Architecture

```
Client Request
    ↓
Nginx (Port 80/443)
    ↓
FastAPI App (Port 8002)
    ↓
Database/External APIs
```

---

## 🚀 Production Deployment (with SSL)

### Prerequisites
1. SSL certificates from Let's Encrypt (Certbot)
2. Domain: `nhchatbot.hellonotionhive.com`
3. Certificates location: `/etc/letsencrypt/live/nhchatbot.hellonotionhive.com/`

### Deployment Steps

1. **Verify SSL certificates exist:**
   ```bash
   sudo ls -la /etc/letsencrypt/live/nhchatbot.hellonotionhive.com/
   ```

2. **Start with nginx:**
   ```bash
   sudo docker compose -f docker-compose.nginx.yaml up -d --build
   ```

3. **Check logs:**
   ```bash
   # Application logs
   docker logs nh-chatbot -f
   
   # Nginx logs
   docker logs nh-chatbot-nginx -f
   
   # Or check log files
   tail -f nginx/logs/access.log
   tail -f nginx/logs/error.log
   ```

4. **Test endpoints:**
   ```bash
   # Health check
   curl https://nhchatbot.hellonotionhive.com/healthz
   
   # API test
   curl https://nhchatbot.hellonotionhive.com/
   ```

5. **Stop services:**
   ```bash
   sudo docker compose -f docker-compose.nginx.yaml down
   ```

---

## 🧪 Local Development (without SSL)

### Deployment Steps

1. **Start local environment:**
   ```bash
   docker compose -f docker-compose.local.yaml up -d --build
   ```

2. **Access the application:**
   - API: http://localhost:8080
   - Health Check: http://localhost:8080/healthz
   - API Docs: http://localhost:8080/docs

3. **Stop services:**
   ```bash
   docker compose -f docker-compose.local.yaml down
   ```

---

## 🔧 Configuration Files

### Structure
```
nginx/
├── nginx.conf                  # Main nginx config
├── conf.d/
│   ├── chatbot.conf           # Production config (SSL)
│   └── local.conf             # Local dev config (no SSL)
└── logs/                      # Nginx log files
```

### Production Config (`nginx/conf.d/chatbot.conf`)
- HTTPS on port 443
- HTTP to HTTPS redirect
- SSL/TLS 1.2 & 1.3
- WebSocket support
- Security headers
- 300s timeouts

### Local Config (`nginx/conf.d/local.conf`)
- HTTP only on port 8080
- No SSL required
- Same proxy settings

---

## 🔐 SSL Certificate Renewal

### Manual Renewal
```bash
# Stop nginx temporarily
sudo docker compose -f docker-compose.nginx.yaml stop nginx

# Renew certificates
sudo certbot renew

# Restart nginx
sudo docker compose -f docker-compose.nginx.yaml start nginx
```

### Automatic Renewal (Recommended)
Add to crontab:
```bash
# Edit crontab
sudo crontab -e

# Add this line (checks twice daily)
0 0,12 * * * certbot renew --quiet --deploy-hook "docker compose -f /path/to/docker-compose.nginx.yaml restart nginx"
```

---

## 🔍 Troubleshooting

### 1. Nginx won't start
```bash
# Check nginx config syntax
docker compose -f docker-compose.nginx.yaml exec nginx nginx -t

# Check logs
docker logs nh-chatbot-nginx
```

### 2. SSL certificate errors
```bash
# Verify certificate files exist
sudo ls -la /etc/letsencrypt/live/nhchatbot.hellonotionhive.com/

# Check certificate expiry
sudo certbot certificates
```

### 3. Cannot connect to backend
```bash
# Check if backend is running
docker ps | grep nh-chatbot

# Check backend health
curl http://localhost:8002/
```

### 4. 502 Bad Gateway
- Backend container not running
- Wrong upstream port
- Backend crashed (check logs)

### 5. Permission denied (logs)
```bash
# Create log directory
mkdir -p nginx/logs
chmod 755 nginx/logs
```

---

## 📊 Monitoring

### Check Service Status
```bash
# All containers
docker ps

# Specific service
docker ps --filter name=nh-chatbot
```

### View Logs
```bash
# Real-time logs
docker logs nh-chatbot-nginx -f --tail 100

# Check access logs
tail -f nginx/logs/access.log

# Check error logs
tail -f nginx/logs/error.log
```

### Health Checks
```bash
# Nginx health
curl http://localhost:80/healthz

# Backend health (direct)
curl http://localhost:8002/

# Production health
curl https://nhchatbot.hellonotionhive.com/healthz
```

---

## 🔄 Updating Configuration

1. **Edit nginx config:**
   ```bash
   nano nginx/conf.d/chatbot.conf
   ```

2. **Test configuration:**
   ```bash
   docker compose -f docker-compose.nginx.yaml exec nginx nginx -t
   ```

3. **Reload nginx (without downtime):**
   ```bash
   docker compose -f docker-compose.nginx.yaml exec nginx nginx -s reload
   ```

---

## 🌐 Direct Server Deployment (Without Docker)

If you want to use your current server's nginx directly:

1. **Copy production config to server:**
   ```bash
   sudo cp nginx/conf.d/chatbot.conf /etc/nginx/sites-available/nhchatbot
   sudo ln -s /etc/nginx/sites-available/nhchatbot /etc/nginx/sites-enabled/
   ```

2. **Update the proxy_pass to point to your FastAPI:**
   ```nginx
   # Change from:
   proxy_pass http://fastapi_backend;
   
   # To:
   proxy_pass http://127.0.0.1:8002;
   ```

3. **Test and reload:**
   ```bash
   sudo nginx -t
   sudo systemctl reload nginx
   ```

4. **Start only the FastAPI app:**
   ```bash
   docker compose up -d --build
   ```

---

## 🔒 Security Notes

- SSL certificates automatically renewed by Certbot
- HSTS header enabled (1 year)
- Security headers configured
- WebSocket support enabled
- 300s timeout for long-running requests
- XSS and clickjacking protection

---

## 📝 Environment Variables

No additional environment variables needed for nginx. All configuration is file-based.

---

## 🎯 Quick Reference

| Environment | Command | Access URL |
|------------|---------|------------|
| **Production** | `docker compose -f docker-compose.nginx.yaml up -d` | https://nhchatbot.hellonotionhive.com |
| **Local Dev** | `docker compose -f docker-compose.local.yaml up -d` | http://localhost:8080 |
| **Direct (no nginx)** | `docker compose up -d` | http://localhost:8002 |

---

## 📞 Support

For issues:
1. Check logs first
2. Verify configuration syntax
3. Test backend directly
4. Check firewall/ports
5. Review SSL certificates
