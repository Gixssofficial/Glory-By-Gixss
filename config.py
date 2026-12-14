"""Runtime configuration for Railway and local deployments."""
import os

WEB_PORT = int(os.environ.get("PORT") or os.environ.get("SERVER_PORT") or 20000)
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "CHANGE_THIS_ADMIN_PASSWORD")
AUTO_JOIN_CLAN_ID = os.environ.get("AUTO_JOIN_CLAN_ID", "")
DATA_DIR = os.environ.get("DATA_DIR", os.path.dirname(os.path.abspath(__file__)))
