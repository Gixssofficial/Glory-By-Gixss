# -*- coding: utf-8 -*-
"""Backward compatibility alias.

Older builds imported ``JXETeam_pb2`` / ``NARUTO_XT``; the actual generated module
in this project is ``NARUTOTeam_pb2``. Re-export it so legacy imports keep working.
"""
from NARUTOTeam_pb2 import *  # noqa: F401,F403
