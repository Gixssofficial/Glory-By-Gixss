# GIXSS GLORY — Railway Deployment

## Deploy
1. Upload this project to a private GitHub repository.
2. In Railway, create a project and choose **Deploy from GitHub Repo**.
3. Select the repository. Railway will build with the included `Dockerfile`.
4. In the service's **Variables** tab, set:
   - `ADMIN_PASSWORD` = a new strong admin password (do not use the old default).
   - `AUTO_JOIN_CLAN_ID` = optional; leave empty if unused.
5. Deploy, then open **Settings → Networking → Generate Domain**.
6. Open the generated HTTPS domain.

## Runtime
The app binds to `0.0.0.0` and reads Railway's injected `PORT` (or `SERVER_PORT`).
The app start command is `python app.py`.

## Important
- Never commit `.env`, passwords, tokens, or private account data.
- The default admin password is intentionally a placeholder. Set `ADMIN_PASSWORD` in Railway Variables before deployment.
- Railway's container filesystem may be ephemeral. Data files written by the app can be lost when the service is redeployed/recreated. Use a persistent volume or external database if you need durable accounts/configuration.
- This package prepares the app for Railway; it does not deploy to your Railway account or verify a live deployment.
