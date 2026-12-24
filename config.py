"""
GIXSS GLORY local configuration.
Edit this file directly; no Pterodactyl environment variables are required.
"""
import os

WEB_PORT = int(os.environ.get("PORT") or os.environ.get("SERVER_PORT") or 20000)
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "CHANGE_THIS_ADMIN_PASSWORD")
AUTO_JOIN_CLAN_ID = os.environ.get("AUTO_JOIN_CLAN_ID", "")

# Glory settings
GLORY_PER_MATCH_CAP = int(os.environ.get("GLORY_PER_MATCH_CAP", "50000") or 50000)  # Max glory per bot per match
GLORY_MILESTONE_TARGET = int(os.environ.get("GLORY_MILESTONE_TARGET", "50") or 50)
GLORY_MILESTONE_MAX = int(os.environ.get("GLORY_MILESTONE_MAX", "80") or 80)
