"""Loopback-only static preview with HTTP byte ranges for video seeking."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit
import argparse, re, os

DOCS = Path(__file__).resolve().parents[1] / "docs"

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        self._range = None
        super().__init__(*args, directory=str(DOCS), **kwargs)

    def translate_path(self, path):
        # The optional GitHub Pages repository prefix exercises relative URLs locally.
        parts = urlsplit(path)
        if parts.path.startswith('/FIXLAB/'):
            path = urlunsplit(('', '', parts.path[len('/FIXLAB'):], parts.query, parts.fragment))
        return super().translate_path(path)

    def send_head(self):
        self._range = None
        raw = self.headers.get("Range")
        path = Path(self.translate_path(self.path))
        if not raw or not path.is_file():
            return super().send_head()
        try:
            file = path.open("rb")
            size = os.fstat(file.fileno()).st_size
        except OSError:
            self.send_error(404); return None
        match = re.fullmatch(r"bytes=(\d*)-(\d*)", raw.strip())
        if not match or not any(match.groups()) or size == 0:
            file.close(); self.send_response(416); self.send_header("Content-Range",f"bytes */{size}"); self.end_headers(); return None
        a, b = match.groups()
        if a:
            start = int(a); end = min(int(b), size-1) if b else size-1
        else:
            start = max(0,size-int(b)); end = size-1
        if start > end or start >= size:
            file.close(); self.send_response(416); self.send_header("Content-Range",f"bytes */{size}"); self.end_headers(); return None
        self._range = (start,end)
        self.send_response(206); self.send_header("Content-Type", self.guess_type(str(path)))
        self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.send_header("Content-Length", str(end-start+1))
        self.end_headers()
        file.seek(start)
        return file

    def end_headers(self):
        self.send_header("Accept-Ranges","bytes")
        super().end_headers()

    def copyfile(self, source, outputfile):
        if self._range is None:
            return super().copyfile(source, outputfile)
        remaining = self._range[1]-self._range[0]+1
        try:
            while remaining:
                chunk = source.read(min(128*1024,remaining))
                if not chunk: break
                outputfile.write(chunk)
                remaining -= len(chunk)
        except (BrokenPipeError, ConnectionResetError):
            pass

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--port", type=int, default=8000)
    args = ap.parse_args()
    print(f"FIXLAB: http://127.0.0.1:{args.port}/", flush=True)
    ThreadingHTTPServer(("127.0.0.1",args.port),Handler).serve_forever()
