# GIXSS GLORY — Railway Deployment

## Deploy
1. Push the contents of this folder to a **private GitHub repository**.
2. In Railway, create a project with **Deploy from GitHub Repo** and select the repository. Railway will build using `Dockerfile`.
3. In the service **Variables**, set:
   - `ADMIN_PASSWORD` = a new, strong password. Do not use the placeholder.
   - `DATA_DIR` = `/app/data` (already configured in the Docker image).
   - `AUTO_JOIN_CLAN_ID` = optional; leave empty if unused.
4. In **Settings → Volumes**, add a volume mounted at `/app/data` so JSON records and team files survive redeployments.
5. Deploy, then open **Settings → Networking → Generate Domain**.

## Runtime
- Starts with `python app.py`.
- Binds to `0.0.0.0` and uses Railway's injected `PORT`.
- Health endpoint: `/health`.
- Python runtime: 3.11 (matches the Docker image).

## Important
- Do not commit `.env`, passwords, tokens, account credentials, or private data.
- The default admin password is only a placeholder; set `ADMIN_PASSWORD` before exposing the service.
- Persistent JSON storage is configured through `DATA_DIR`. The recommended Railway volume mount is `/app/data`. Without a volume, data may be lost when the container is replaced.
- Bundled team JSON files are copied into the persistent `teams` directory on first startup if they are not already present.
- The archive is prepared for Railway but is not deployed to your Railway account and a live deployment cannot be verified from here.
