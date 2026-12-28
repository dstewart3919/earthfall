"""The test server for the benchmark: bench/ in the place of pack/, and the two headers that give the page a fine clock."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
class H(SimpleHTTPRequestHandler):
    def translate_path(self, p): return super().translate_path(p.replace('/pack/', '/bench/', 1))
    def end_headers(self):
        self.send_header('Cross-Origin-Opener-Policy', 'same-origin'); self.send_header('Cross-Origin-Embedder-Policy', 'require-corp'); self.send_header('Cross-Origin-Resource-Policy', 'cross-origin'); self.send_header('Cache-Control', 'no-store'); super().end_headers()
    def log_message(self, *a): pass
ThreadingHTTPServer(('127.0.0.1', 8793), H).serve_forever()
