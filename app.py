import os
from http.server import HTTPServer, SimpleHTTPRequestHandler

# Render y otros servicios indican el puerto con la variable PORT.
# Si no existe (por ejemplo en tu PC), se usa el 8000.
PUERTO = int(os.environ.get("PORT", "8000"))


def main() -> None:
    servidor = HTTPServer(("0.0.0.0", PUERTO), SimpleHTTPRequestHandler)
    print(f"Servidor escuchando en el puerto {PUERTO}", flush=True)
    servidor.serve_forever()


if __name__ == "__main__":
    main()
