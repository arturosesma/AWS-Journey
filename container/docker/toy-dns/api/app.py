"""toy-dns api: looks up a name in the database and redirects the browser to it."""

import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

import psycopg  # PostgreSQL driver: pip install "psycopg[binary]"

# Settings come from environment variables, so no password is written in the code.
DB_HOST = os.environ.get("DB_HOST", "db")          # the database CONTAINER NAME
DB_USER = os.environ.get("DB_USER", "postgres")
DB_NAME = os.environ.get("DB_NAME", "postgres")
DB_PASSWORD = os.environ["DB_PASSWORD"]            # required: no default
PORT = 8000                                        # port inside the container

def find_address(name):
    """Return the address stored for this name, or None if it is not there."""
    with psycopg.connect(
        host=DB_HOST, user=DB_USER, dbname=DB_NAME,
        password=DB_PASSWORD, connect_timeout=3,
    ) as connection:
        # %s keeps the user's text as data, never as SQL (stops SQL injection).
        row = connection.execute(
            "SELECT address FROM domains WHERE name = %s", (name,)
        ).fetchone()
    return row[0] if row else None


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        name = parse_qs(url.query).get("name", [""])[0].strip().lower()

        if url.path != "/go" or not name:
            self.reply(400, "Use /go?name=pizza.local")
            return

        try:
            address = find_address(name)
        except psycopg.Error as error:
            print("database error:", error)
            self.reply(503, "cannot talk to the database")
            return

        if address is None:
            self.reply(404, "name not found")
            return

        self.send_response(302)                    # 302 = "go over there"
        self.send_header("Location", address)
        self.end_headers()

    def reply(self, status, message):
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write((message + "\n").encode())


if __name__ == "__main__":
    print(f"api listening on port {PORT}", flush=True)
    # 0.0.0.0 = accept connections from outside the container, not only from inside.
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
