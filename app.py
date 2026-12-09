import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path

from labels import load_sample, get_labels, get_suggestions

HOST, PORT = "127.0.0.1", 8000
PAGE = Path(__file__).parent / "templates" / "review.html"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send(200, "text/html; charset=utf-8", PAGE.read_bytes())
        elif self.path == "/api/sample":
            # Everything the page needs except the labels and suggestions.
            data = load_sample()
            for applicant in data["applicants"].values():
                applicant.pop("labels")
                applicant.pop("extra")
                applicant.pop("suggestions")
            self.send_json(data)
        elif self.path == "/api/labels":
            data = load_sample()
            self.send_json({aid: get_labels(data, aid) for aid in data["applicants"]})
        elif self.path == "/api/suggestions":
            data = load_sample()
            self.send_json({aid: get_suggestions(data, aid) for aid in data["applicants"]})
        else:
            self.send(404, "text/plain; charset=utf-8", b"Not found")

    def send_json(self, obj):
        self.send(200, "application/json; charset=utf-8",
                  json.dumps(obj, ensure_ascii=False).encode("utf-8"))

    def send(self, code, content_type, body):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print(f"Open http://{HOST}:{PORT}  (Ctrl+C to stop)")
    try:
        HTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        pass
