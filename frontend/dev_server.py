"""Serves the front end on port 5500 and forwards /locations and /route
to the backend on port 8000, so the backend needs no changes (no CORS setup).

Run: python frontend/dev_server.py
"""
import functools
import http.server
import pathlib
import urllib.error
import urllib.request

BACKEND = "http://127.0.0.1:8000"


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?")[0] not in ("/locations", "/route"):
            return super().do_GET()
        try:
            with urllib.request.urlopen(BACKEND + self.path, timeout=15) as response:
                status, body = response.status, response.read()
        except urllib.error.HTTPError as error:
            status, body = error.code, error.read()
        except OSError:
            status, body = 502, b'{"detail": "Backend is not running"}'
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    handler = functools.partial(Handler, directory=str(pathlib.Path(__file__).parent))
    print("Open http://localhost:5500")
    http.server.ThreadingHTTPServer(("127.0.0.1", 5500), handler).serve_forever()
