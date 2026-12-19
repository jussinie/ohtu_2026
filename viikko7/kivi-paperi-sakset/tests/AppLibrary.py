import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path


class AppLibrary:
    def __init__(self, port=5002):
        self._default_port = int(port)
        self._processes = {}

    def start_application(self, port=None):
        target_port = int(port) if port is not None else self._default_port
        root = Path(__file__).resolve().parent.parent
        env = os.environ.copy()
        env["PORT"] = str(target_port)
        process = subprocess.Popen(
            [sys.executable, str(root / "src" / "app.py")],
            cwd=str(root),
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        self._processes[target_port] = process
        self._wait_until_ready(target_port, process)

    def stop_application(self, port=None):
        target_port = int(port) if port is not None else self._default_port
        process = self._processes.pop(target_port, None)
        if process is not None and process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()

    def wait_until_application_stopped(self, port=None, timeout=5.0):
        target_port = int(port) if port is not None else self._default_port
        process = self._processes.get(target_port)
        if process is None:
            raise RuntimeError(f"No application tracked on port {target_port}")
        try:
            process.wait(timeout=float(timeout))
        except subprocess.TimeoutExpired as exc:
            raise AssertionError(
                f"Application on port {target_port} did not stop within {timeout}s"
            ) from exc
        self._processes.pop(target_port, None)

    def _wait_until_ready(self, port, process, timeout=10.0):
        url = f"http://127.0.0.1:{port}/"
        deadline = time.time() + timeout
        while time.time() < deadline:
            if process.poll() is not None:
                raise RuntimeError("Flask application exited unexpectedly")
            try:
                with urllib.request.urlopen(url, timeout=1) as response:
                    if response.status == 200:
                        return
            except Exception:
                time.sleep(0.1)
        raise TimeoutError(f"Application did not start at {url} within {timeout}s")
