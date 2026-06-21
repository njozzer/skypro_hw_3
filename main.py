import json
from http.server import BaseHTTPRequestHandler, HTTPServer
import time


hostName = "localhost"
serverPort = 8080

class MyServer(BaseHTTPRequestHandler):
    """ 
        Специальный класс, который отвечает за 
        обработку входящих запросов от клиентов
    """
    def send_error(self, code, message = None, explain = None):
        if code == 404:
            self.log_error("Code %d: Serving custom 404.html page", code)
            self.send_response(code)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            with open("404.html", "rb") as f:
                self.wfile.write(f.read())
        if code ==500:
            self.send_response(code)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(bytes(message, "utf-8"))

    def do_GET(self):
        """ Метод для обработки входящих GET-запросов """
        try:
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            with open('contacts.html', 'r', encoding='utf-8') as file:
                html_content = file.read()
            self.end_headers()
            self.wfile.write(bytes(html_content, 'utf-8'))
        except Exception as e:
            self.send_error(500, message=f"Internal Server Error: {str(e)}")
    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        raw_body = self.rfile.read(content_length)
        try:
            data = json.loads(raw_body.decode('utf-8'))
            self.send_response(200)
            response_data = {"status": "success", "received": data}
            self.send_header('Content-Type', 'application/json')

            response_bytes = json.dumps(response_data).encode('utf-8')
            self.send_header('Content-Length', str(len(response_bytes)))
            self.end_headers()
            self.wfile.write(response_bytes)
            print(f"Incoming POST request: {data}")
        except Exception as e:
            self.send_error(500, message=f"Internal Server Error: {str(e)}")

if __name__ == "__main__":        
    # Инициализация веб-сервера, который будет по заданным параметрах в сети
    # принимать запросы и отправлять их на обработку специальному классу, который был описан выше
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        # Cтарт веб-сервера в бесконечном цикле прослушивания входящих запросов
        webServer.serve_forever()
    except KeyboardInterrupt:
        # Корректный способ остановить сервер в консоли через сочетание клавиш Ctrl + C
        pass

    # Корректная остановка веб-сервера, чтобы он освободил адрес и порт в сети, которые занимал
    webServer.server_close()
    print("Server stopped.")