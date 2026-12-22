from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"healthy")
        elif self.path == "/":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"M06 DevSecOps Security Lab")
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    # The container requires an external interface binding.
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()  # nosec B104 - Required for container network access
