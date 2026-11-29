# -*- coding: utf-8 -*-
"""Roo Code (v1.3.5) — Windows x64 Workspace Configuration."""
from dataclasses import dataclass


@dataclass(frozen=True)
class WorkspaceProfile:
    name: str = "Roo Code"
    version: str = "v1.3.5"
    platform: str = "Windows-10-11-x64"
    portable: bool = True
