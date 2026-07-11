import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()

        message = """
        <html>
        <head>
            <title>Python Simple</title>
        </head>
        <body>
            <h1>Hello, World!</h1>
            <p><b>Python Simple</b> app for testing purpose...</p>
        </body>
        </html>
        """

        self.wfile.write(message.encode("utf-8"))

PORT = int(os.environ.get("PORT", 8000))
server = ThreadingHTTPServer(("0.0.0.0", PORT), SimpleHandler)

print(f"Server running at http://localhost:{PORT}")
print("Press CTRL+C to stop")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nStopping server...")
    server.shutdown()
    server.server_close()
    print("Server stopped.")