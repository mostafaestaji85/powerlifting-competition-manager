"""Locations of bundled resources and user data."""
import os
import sys

SOURCE_DIR = os.path.dirname(os.path.abspath(__file__))
# User data lives next to the .exe when frozen, next to the source otherwise.
DATA_DIR = os.path.dirname(sys.executable) if getattr(sys, "frozen", False) else SOURCE_DIR


def resource_path(relative_path):
    return os.path.join(getattr(sys, "_MEIPASS", SOURCE_DIR), relative_path)
