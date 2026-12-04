"""Render a fixture using the installed CLI, allowing only loopback requests."""
import json
import os
import shutil
import socket
import subprocess
import tempfile
import time
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import urlopen

from playwright.sync_api import sync_playwright


def main() -> None:
    with tempfile.TemporaryDirectory() as directory:
        trace = Path(directory) / "trace.json"
        trace.write_text(json.dumps({
            "id": "smoke", "computedAt": "2026-01-01T00:00:00Z", "query": "Wheel smoke test",
            "weights": {"vector": 1, "graph": 0, "intent": "conceptual"},
            "confidence": {"score": 1, "uncertainty": 0, "rationale": "fixture"},
            "graph": {"nodes": [{"id": "one", "type": "Document", "label": "Wheel fixture",
                                 "active": True, "position": {"x": 0, "y": 0}}], "edges": []},
            "steps": [], "metrics": {"queryTimeSec": 0},
        }), encoding="utf-8")
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        origin = f"http://127.0.0.1:{port}"
        cli = shutil.which("graphsight")
        assert cli, "Install the wheel and activate its environment first"
        process = subprocess.Popen([cli, str(trace), "--port", str(port), "--no-browser"], cwd=directory)
        try:
            for _ in range(100):
                if process.poll() is not None:
                    raise RuntimeError("Viewer exited during startup")
                try:
                    with urlopen(origin, timeout=1):
                        break
                except OSError:
                    time.sleep(0.1)
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
                page = browser.new_page()
                errors: list[str] = []
                page.on("pageerror", lambda error: errors.append(str(error)))

                def local_only(route):
                    if urlsplit(route.request.url).netloc == f"127.0.0.1:{port}":
                        route.continue_()
                    else:
                        errors.append(route.request.url)
                        route.abort()

                page.route("**/*", local_only)
                page.goto(f"{origin}/memory/import?src=/__trace__.json")
                page.locator(".react-flow__node").get_by_text("Wheel fixture", exact=True).wait_for()
                assert not errors, errors
                browser.close()
        finally:
            process.terminate()
            process.wait(timeout=10)


if __name__ == "__main__":
    main()
