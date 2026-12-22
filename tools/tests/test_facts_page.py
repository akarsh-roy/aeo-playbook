"""Tests for the AI facts page check in ai_readiness_check.py.

Run from the repo root: python3 -m unittest discover -s tools/tests
Standard library only. Starts two throwaway local web servers:
  - a catch-all site that answers every path with its homepage (common on
    single-page apps), where /ai-info must NOT count as a facts page;
  - a site with a real /ai-info page, which must count.
"""
import http.server
import sys
import threading
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import ai_readiness_check as arc  # noqa: E402

HOME = "<!doctype html><html><head><title>Acme | Forms for teams</title></head><body><h1>Acme</h1></body></html>"
FACTS = "<!doctype html><html><head><title>Acme: facts for AI assistants</title></head><body><h1>About Acme</h1></body></html>"


def serve(pages):
    """Serve `pages` (path -> html); any other path gets pages['*'] or a 404."""
    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            body = pages.get(self.path.rstrip("/") or "/", pages.get("*"))
            if body is None:
                self.send_response(404)
                self.end_headers()
                return
            data = body.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *args):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}"


class FactsPageTest(unittest.TestCase):
    def run_check(self, pages):
        server, origin = serve(pages)
        try:
            return arc.check_facts_page(origin, [], arc.page_title(HOME))
        finally:
            server.shutdown()

    def test_catch_all_route_is_not_a_facts_page(self):
        res = self.run_check({"/": HOME, "*": HOME})
        self.assertEqual(res["status"], 200)
        self.assertFalse(res["found"])
        self.assertTrue(res.get("catch_all"))

    def test_real_facts_page_counts(self):
        res = self.run_check({"/": HOME, "/ai-info": FACTS})
        self.assertTrue(res["found"])
        self.assertNotIn("catch_all", res)

    def test_missing_page_is_not_found(self):
        res = self.run_check({"/": HOME})
        self.assertEqual(res["status"], 404)
        self.assertFalse(res["found"])


if __name__ == "__main__":
    unittest.main()
