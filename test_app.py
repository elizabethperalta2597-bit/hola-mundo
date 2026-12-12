import threading
import unittest
import urllib.request
from functools import partial
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

import app

RAIZ = Path(__file__).resolve().parent


class PruebasApp(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        manejador = partial(SimpleHTTPRequestHandler, directory=str(RAIZ))
        cls.servidor = HTTPServer(("127.0.0.1", 0), manejador)
        cls.puerto = cls.servidor.server_address[1]
        cls.hilo = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.hilo.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()
        cls.servidor.server_close()

    def test_puerto_valido(self):
        self.assertIsInstance(app.PUERTO, int)
        self.assertGreater(app.PUERTO, 0)

    def test_pagina_principal_responde_200(self):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.puerto}/") as r:
            self.assertEqual(r.status, 200)
            self.assertIn("text/html", r.headers["Content-Type"])

    def test_devuelve_el_index_html(self):
        esperado = (RAIZ / "index.html").read_bytes()
        with urllib.request.urlopen(f"http://127.0.0.1:{self.puerto}/") as r:
            self.assertEqual(r.read(), esperado)


if __name__ == "__main__":
    unittest.main()
