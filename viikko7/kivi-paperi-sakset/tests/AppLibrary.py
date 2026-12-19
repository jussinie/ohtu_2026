import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path


class AppLibrary:
    def __init__(self, port=5002):
        self._port = int(port)
        self._process = None

    def start_application(self):
        root = Path(__file__).resolve().parent.parent
        env = os.environ.copy()
        env["PORT"] = str(self._port)
        self._process = subprocess.Popen(
            [sys.executable, str(root / "src" / "app.py")],
            cwd=str(root),
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        self._wait_until_ready()

    def stop_application(self):
        if self._process is not None:
            self._process.terminate()
            try:
                self._process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self._process.kill()
            self._process = None

    def _wait_until_ready(self, timeout=10.0):
        url = f"http://127.0.0.1:{self._port}/"
        deadline = time.time() + timeout
        while time.time() < deadline:
            if self._process.poll() is not None:
                raise RuntimeError("Flask application exited unexpectedly")
            try:
                with urllib.request.urlopen(url, timeout=1) as response:
                    if response.status == 200:
                        return
            except Exception:
                time.sleep(0.1)
        raise TimeoutError(f"Application did not start at {url} within {timeout}s")
