# Godspower's DevOps & Cloud Class App

A production-grade Django web application showcasing modern DevOps and Cloud Engineering practices. Built with containerization, monitoring, CI/CD, and cloud-native principles.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Django](https://img.shields.io/badge/Django-5.1-green)
![Docker](https://img.shields.io/badge/Docker-Ready-blue)
![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub_Actions-orange)

---

## Features

| Feature | Description |
|---|---|
| **Health Check API** | Kubernetes-ready `/api/health/` endpoint for liveness/readiness probes |
| **Prometheus Metrics** | `/api/metrics/` exposes CPU, memory, disk in Prometheus format |
| **System Info API** | `/api/sysinfo/` returns full host/container details as JSON |
| **Configuration API** | `/api/config/` shows app config and DevOps stack info |
| **Live Dashboard** | Beautiful real-time monitoring UI with auto-refresh |
| **Docker Container** | Multi-stage build, non-root user, built-in health check |
| **CI/CD Pipeline** | GitHub Actions workflow for build, test, and Docker push |
| **Production Server** | Gunicorn with 4 workers + WhiteNoise for static files |
| **12-Factor App** | All config via environment variables |

---

## Project Structure

```
godspower-devops-app/
├── devopsapp/
│   ├── __init__.py
│   ├── settings.py          # Django settings (env-var driven)
│   ├── urls.py               # URL routing
│   ├── views.py              # API endpoints + dashboard logic
│   ├── wsgi.py               # WSGI entry point
│   └── templates/
│       └── index.html         # Dashboard UI
├── .github/
│   └── workflows/
│       └── ci-cd.yml          # GitHub Actions pipeline
├── manage.py
├── requirements.txt
├── Dockerfile                 # Multi-stage production build
├── .dockerignore
├── .gitignore
└── README.md
```

---

## Quick Start — Run Locally on Windows (VS Code)

### Prerequisites

- [Python 3.10+](https://www.python.org/downloads/) (check "Add to PATH" during install)
- [VS Code](https://code.visualstudio.com/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (for containerized run)
- [Git](https://git-scm.com/downloads)

### Option 1: Run with Python (no Docker)

Open **VS Code Terminal** (`` Ctrl+` ``) and run:

```bash
# 1. Clone or navigate to the project
cd godspower-devops-app

# 2. Create virtual environment
python -m venv venv

# 3. Activate it (Windows)
venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Collect static files
python manage.py collectstatic --noinput

# 6. Run the development server
python manage.py runserver
```

Open your browser: **http://127.0.0.1:8000**

### Option 2: Run with Docker

Make sure Docker Desktop is running, then:

```bash
# 1. Build the image
docker build -t godspower-devops-app .

# 2. Run the container
docker run -d -p 8000:8000 --name devops-app godspower-devops-app

# 3. Open in browser
start http://localhost:8000
```

To stop:

```bash
docker stop devops-app
docker rm devops-app
```

---

## Push to GitHub

```bash
# 1. Create a new repo on GitHub (don't add README — you already have one)

# 2. Initialize git and push
git init
git add .
git commit -m "Initial commit: Godspower's DevOps & Cloud Class App"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/godspower-devops-app.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

---

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Dashboard UI |
| `/api/health/` | GET | Health check (JSON) |
| `/api/metrics/` | GET | Prometheus metrics (text) |
| `/api/sysinfo/` | GET | System information (JSON) |
| `/api/config/` | GET | App configuration (JSON) |

### Example: Health Check

```json
{
  "status": "healthy",
  "timestamp": "2026-02-27T12:00:00Z",
  "service": "godspower-devops-app",
  "version": "1.0.0"
}
```

---

## Environment Variables

| Variable | Default | Description |
|---|---|---|
| `DJANGO_SECRET_KEY` | dev key | Secret key (change in production!) |
| `DJANGO_DEBUG` | `True` | Debug mode |
| `DJANGO_ALLOWED_HOSTS` | `*` | Allowed hosts (comma-separated) |
| `APP_VERSION` | `1.0.0` | Application version |
| `ENVIRONMENT` | `development` | Environment name |
| `PORT` | `8000` | Server port |

---

## CI/CD Pipeline

The included GitHub Actions workflow (`.github/workflows/ci-cd.yml`) does:

1. **On every push/PR to main:**
   - Installs Python 3.12 and dependencies
   - Runs Django system checks
   - Builds Docker image
   - Starts container and tests `/api/health/`

2. **On push to main only:**
   - Pushes Docker image to Docker Hub

### Setup Docker Hub Push

1. Go to your GitHub repo → Settings → Secrets and variables → Actions
2. Add these secrets:
   - `DOCKER_USERNAME` — your Docker Hub username
   - `DOCKER_PASSWORD` — your Docker Hub access token

---

## Hosting Options

### AWS (EC2)

```bash
# SSH into your EC2 instance
ssh -i your-key.pem ec2-user@your-ip

# Install Docker
sudo yum install -y docker
sudo systemctl start docker

# Pull and run
docker pull your-dockerhub/godspower-devops-app:latest
docker run -d -p 80:8000 --name devops-app godspower-devops-app:latest
```

### Render (Free Tier)

1. Push to GitHub
2. Go to [render.com](https://render.com) → New Web Service
3. Connect your GitHub repo
4. Set build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput`
5. Set start command: `gunicorn devopsapp.wsgi:application --bind 0.0.0.0:$PORT`

### Railway

1. Push to GitHub
2. Go to [railway.app](https://railway.app) → New Project → Deploy from GitHub
3. It auto-detects the Dockerfile and deploys

---

## License

Built for educational purposes — Godspower's DevOps & Cloud Engineering Class.
