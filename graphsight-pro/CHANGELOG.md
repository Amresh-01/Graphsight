# graphsight-pro changelog

## Unreleased

- Build tagged releases from `VERSION` and publish wheels and source distributions to PyPI with provenance.

- Build the offline viewer from its own frontend entry with `npm --prefix frontend run build:viewer`. CI runs the viewer and adapter suites and opens the installed wheel in Chromium on Python 3.10–3.13.

- Read the installed distribution version from package metadata. Correct installation instructions and project links.
- Typecheck the standalone viewer in CI and run push checks only on main.

## 0.1.0 — 2026-10-25

- Initial PyPI release of the standalone viewer with trace import, run history, and run comparison.
