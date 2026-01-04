# Sovereign Tier Setup Guide 🏛️

Follow these steps to deploy AutoForge-X in a production-ready sovereign environment.

## 1. Prerequisites
- **Docker Engine v24+** and **Docker Compose v2.20+**.
- **Python 3.10+** (for CLI usage).
- **Node.js 18+** (for local frontend development).
- **OpenAI API Key** (Sovereign Tier requires high-reasoning models).

## 2. Environment Configuration
Create your `.env` file from the provided example:
```bash
cp .env.example .env
```
Key variables to verify:
- `REDIS_HOST`: Set to `redis` for Docker or `localhost` for local dev.
- `LOG_LEVEL`: Use `INFO` for production, `DEBUG` for development.

## 3. Launching the Core
Ignite the entire ecosystem with a single command:
```bash
docker-compose up -d --build
```
This will start:
- **Core AI API** at `http://localhost:8000`
- **Sovereign Dashboard** at `http://localhost:3000`
- **Redis Persistence** at `localhost:6379`

## 4. Governance & Monitoring
- **Logs**: Access structured JSON logs via `docker logs autoforge-core-ai`.
- **Health**: Verify the system status at `http://localhost:8000/health`.
- **Dashboard**: Monitor agent reasoning live at `http://localhost:3000`.

## 5. CLI Sovereign Interaction
```bash
# Local setup
pip install -r core-ai/requirements.txt
# Trigger a build
python cli/autoforge.py build "Forge a high-performance Rust microservice"
```

## 6. Enterprise Deployment (K8s)
For hyperscale deployment, use the provided Helm-ready manifests:
```bash
kubectl apply -f docs/k8s-template.yaml
```

---
AutoForge-X: Dominion in every line.
