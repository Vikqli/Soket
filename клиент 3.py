import socket
import threading

def receive_messages(sock):
    while True:
        try:
            message = sock.recv(1024).decode('utf-8')
            if message:
                print(f"\n{message}")
                print("> ", end="", flush=True)
        except:
            print("Соединение прервано...")
            break
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 5267))
thread = threading.Thread(target=receive_messages, args=(client,))
thread.daemon = True
thread.start()
print("Подключено к серверу")
print("Если ты первый, ты администратор!")
print('Напишите (выход) для выхода..\n')

while True:
    message = input("> ")
    if message.lower() == 'выход':
        break
    client.send(message.encode('utf-8'))
client.close()