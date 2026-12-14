"""
GIXSS GLORY local configuration.
Edit this file directly; no Pterodactyl environment variables are required.
"""
import os

WEB_PORT = int(os.environ.get("PORT") or os.environ.get("SERVER_PORT") or 20000)
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "CHANGE_THIS_ADMIN_PASSWORD")
AUTO_JOIN_CLAN_ID = os.environ.get("AUTO_JOIN_CLAN_ID", "")
