#!/usr/bin/env python3
"""HTTP origin for the isolated SAD UD04 lab; no external dependencies."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import sys


class Handler(BaseHTTPRequestHandler):
    requests = 0

    def do_GET(self):
        type(self).requests += 1
        body = (
            f"ORIGEN-DEMO puerto={self.server.server_port} "
            f"peticion={type(self).requests}\n"
        ).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Cache-Control", "public, max-age=60")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args), flush=True)


def main():
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        raise SystemExit(f"Uso: {sys.argv[0]} PUERTO")
    port = int(sys.argv[1])
    server = ThreadingHTTPServer(("192.168.57.20", port), Handler)
    print(f"origen ficticio escuchando en 192.168.57.20:{port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
