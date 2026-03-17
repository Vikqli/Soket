import socket
import threading

class BroadcastServer:
    def __init__(self, host='0.0.0.0', port=5267):
        self.host = host
        self.port = port
        self.server_socket = None
        self.clients = []
        self.admin = None
        self.running = True
    def broadcast_message(self, message, sender_socket):
        for client in self.clients[:]:
            if client != sender_socket:
                try:
                    client.send(message.encode('utf-8'))
                except:
                    self.clients.remove(client)
    def start(self):
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(5)
            print("Сервер запущен на порту 5267")
            print("Первый клиент станет Администратором...")
            print("Ожидаем клиентов...")
            while self.running:
                try:
                    client_socket, client_address = self.server_socket.accept()
                    print(f"Новый клиент: {client_address}")

                    client_thread = threading.Thread(
                        target=self.handle_client,
                        args=(client_socket, client_address)
                    )
                    client_thread.daemon = True
                    client_thread.start()
                except socket.error:
                    break
        except Exception as e:
            print(f"Ошибка сервера...: {e}")
        finally:
            self.shutdown()
    def handle_client(self, client_socket, client_address):
        if self.admin is None:
            self.admin = client_socket
            role = "АДМИНИСТРАТОР"
            client_socket.send("Ты админ, поздравляем! Ты модешь писать...".encode('utf-8'))
        else:
            role = "ОБЫЧНЫЙ КЛИЕНТ"
            client_socket.send("Ты клиент, ты только получаешь уведомления".encode('utf-8'))
        self.clients.append(client_socket)
        print(f"подключился {role}: {client_address}")
        try:
            while True:
                data = client_socket.recv(1024).decode('utf-8')
                if not data:
                    break
                if client_socket == self.admin:
                    print(f"Администратор [{client_address}] отправил: {data}")
                    self.broadcast_message(f"Администратор сообщает: {data}", client_socket)
                else:
                    client_socket.send("Ты не можешь писать...".encode('utf-8'))
                    print(f"обычный клиент {client_address} хотел отправить сообщение")
        except (socket.error, ConnectionResetError):
            print(f"клиент {client_address} отключиося")
        finally:
            if client_socket in self.clients:
                self.clients.remove(client_socket)
            if client_socket == self.admin:
                self.admin = None
                print("Администратор отключился")
            client_socket.close()
            print(f"клиент {client_address} отключился")
    def shutdown(self):
        print("Завершение работы сервера")
        self.running = False
        for client in self.clients[:]:
            try:
                client.close()
            except:
                pass
        self.clients.clear()
        if self.server_socket:
            self.server_socket.close()
        print("Сервер обновлен")

def main():
    HOST = '0.0.0.0'
    PORT = 5267
    server = BroadcastServer(HOST, PORT)
    try:
        server.start()
    except KeyboardInterrupt:
        print(" получем сигнал о завершении")
        server.shutdown()

if __name__ == "__main__":
    main()