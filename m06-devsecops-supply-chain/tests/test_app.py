import subprocess
import sys
import time
import unittest
import urllib.error
import urllib.request


class ApplicationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.process = subprocess.Popen(
            [sys.executable, "app/app.py"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        for _ in range(30):
            try:
                with urllib.request.urlopen(
                    "http://127.0.0.1:8080/health", timeout=1
                ) as response:
                    if response.status == 200:
                        break
            except Exception:
                if cls.process.poll() is not None:
                    raise RuntimeError("Application failed to start")
                time.sleep(0.5)
        else:
            cls.process.terminate()
            cls.process.wait(timeout=5)
            raise RuntimeError("Application did not become ready")

    @classmethod
    def tearDownClass(cls):
        if cls.process.poll() is None:
            cls.process.terminate()
            try:
                cls.process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                cls.process.kill()
                cls.process.wait()

    def test_home(self):
        with urllib.request.urlopen("http://127.0.0.1:8080/") as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(response.read(), b"M06 DevSecOps Security Lab")

    def test_health(self):
        with urllib.request.urlopen("http://127.0.0.1:8080/health") as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(response.read(), b"healthy")

    def test_unknown_route(self):
        with self.assertRaises(urllib.error.HTTPError) as error:
            urllib.request.urlopen("http://127.0.0.1:8080/not-found")
        self.assertEqual(error.exception.code, 404)
        error.exception.close()


if __name__ == "__main__":
    unittest.main()
