# -*- coding: utf-8 -*-
"""Backward compatibility alias.

Older builds imported ``JXEFF_pb2`` / ``NARUTO``; the actual generated module in
this project is ``NARUTOFF_pb2``. Re-export it so legacy imports keep working.
"""
from NARUTOFF_pb2 import *  # noqa: F401,F403
