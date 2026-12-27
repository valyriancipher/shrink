import os
import sys
import threading
import functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import webview


def resource_dir():
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, "web")
    return os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def start_local_server(web_root):
    handler = functools.partial(QuietHandler, directory=web_root)
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port


def main():
    web_root = resource_dir()
    server, port = start_local_server(web_root)
    url = f"http://127.0.0.1:{port}/index.html"
    webview.create_window(
        "ValyrianShrink — Pocket Acoustics Lab, RTA Spectrum & RT60 Analyzer",
        url=url,
        width=1280,
        height=820,
        min_size=(900, 620),
        background_color="#090B0E",
    )
    try:
        webview.start(gui="edgechromium", private_mode=False)
    finally:
        server.shutdown()


if __name__ == "__main__":
    main()
