"""Loopback catalog with invented inventory for repair validation."""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def catalog_payload(stock):
    items = [item for item in stock if item["quantity"] != 0]
    return {"count": len(items), "items": items}


SAMPLE_STOCK = (
    {"sku": "sample-blue", "quantity": 7},
    {"sku": "sample-green", "quantity": 0},
    {"sku": "sample-orange", "quantity": -2},
)


class CatalogHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            response = {"status": "ok"}
        elif self.path == "/catalog":
            response = catalog_payload(SAMPLE_STOCK)
        else:
            self.send_error(404)
            return

        body = json.dumps(response).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 8080), CatalogHandler) as server:
        server.serve_forever()
