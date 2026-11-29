"""Serve the existing static site with the GitHub Pages project prefix."""
from argparse import ArgumentParser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class PreviewHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        prefix = '/tril-hygiene'
        if path.startswith(prefix + '/'):
            path = path.removeprefix(prefix)
        return super().translate_path(path)

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()


class PreviewServer(ThreadingHTTPServer):
    request_queue_size = 64


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=4174)
    port = parser.parse_args().port
    site = Path(__file__).resolve().parents[1] / 'site'
    handler = partial(PreviewHandler, directory=site)
    with PreviewServer(('127.0.0.1', port), handler) as server:
        print(f'http://127.0.0.1:{port}/tril-hygiene/', flush=True)
        server.serve_forever()
