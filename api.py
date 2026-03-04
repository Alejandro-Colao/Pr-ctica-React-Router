import json
from http.server import HTTPServer, BaseHTTPRequestHandler

class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200, "ok")
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header("Access-Control-Allow-Headers", "X-Requested-With")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        if self.path == '/users':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            users = [
                {"id": 1, "name": "Vicent", "surname": "Foo", "email": "vicent@example.com"},
                {"id": 2, "name": "María", "surname": "López", "email": "maria@example.com"},
                {"id": 3, "name": "Carlos", "surname": "Martínez", "email": "carlos@example.com"},
                {"id": 4, "name": "Laura", "surname": "Gómez", "email": "laura@example.com"}
            ]
            self.wfile.write(json.dumps(users).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == '__main__':
    server_address = ('127.0.0.1', 8000)
    httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
    print("Servidor API de prueba corriendo en http://127.0.0.1:8000")
    print("Endpoint disponible: http://127.0.0.1:8000/users")
    print("Presiona Ctrl+C para detener el servidor")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    print("\nServidor detenido.")
