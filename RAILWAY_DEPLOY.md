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

## Fixes applied in this build
- `app.py` was truncated mid-file (stopped inside `api_teams()`). The tail was reconstructed:
  helper functions, all `/api/admin/*` endpoints, squad/clan/notice/user routes, `build_web_app()`,
  the `main()` entry point and `web.run_app()`.
- `br_engine.py`: added the missing `decode_protobuf_dict()` / `decode_protobuf_2()` helpers.
- `decode_protobuf_2()` now reads the field number from `.field` (protobuf-decoder 0.4.0 API)
  with a `.id` fallback, so major-login no longer fails silently.
- `StartMatch` message is `StartMatch_pb2.StartUDPMatch` (previously a non-existent class name).
- `reqClan_pb2.py` / `infoClan_pb2.py`: the protobuf runtime-version check is now wrapped in
  `try/except`. `reqClan_pb2` was generated with protobuf 6.30.0 and raised `VersionError`
  on import under a 7.x runtime — the app died before it could start.
- `NARUTO.py` / `NARUTO_XT.py` pointed at non-existent `JXEFF_pb2` / `JXETeam_pb2`;
  they now alias `NARUTOFF_pb2` / `NARUTOTeam_pb2`.
- `requirements.txt`: pinned `protobuf>=7.35.1,<8`, `protobuf-decoder==0.4.0` and bounded the
  other packages so a fresh Railway build resolves a working set.
- `config.py`: default port is `8080` (matches `EXPOSE`), Railway's injected `PORT` still wins.
- `railway.json`: added `healthcheckPath: /health` and a 120s healthcheck timeout.
- Added `.dockerignore` to keep the image small.
