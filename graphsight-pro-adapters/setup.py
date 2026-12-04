"""Use the monorepo release version, or its frozen metadata in an sdist."""
from email.parser import Parser
from pathlib import Path

from setuptools import setup

root = Path(__file__).resolve().parent
metadata = root / "PKG-INFO"
if metadata.is_file():
    version = Parser().parsestr(metadata.read_text(encoding="utf-8"))["Version"]
else:
    version = (root.parent / "VERSION").read_text(encoding="ascii").strip()
setup(version=version)
