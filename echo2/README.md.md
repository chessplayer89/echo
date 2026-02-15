markdown
# Echo сервер и клиент на Python

Сервер принимает соединение от клиента, получает строку и отправляет её обратно (echo). Клиент подключается к серверу, отправляет сообщение и выводит ответ.

## Требования
- Python 3.x
- Операционная система Windows / Linux / macOS

## Файлы
- echo-server.py — серверная часть.
- echo-client.py — клиентская часть.

### Код echo-server.py
```python
import socket

HOST = "0.0.0.0"
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Сервер запущен на {HOST}:{PORT}")
    print("Ожидание подключения...")
    
    conn, addr = s.accept()
    with conn:
        print(f"Подключен клиент: {addr}")
        
        while True:
            data = conn.recv(1024)
            if not data:
                break
            print(f"Получено: {data.decode('utf-8')}")
            conn.sendall(data)  # Отправляем обратно (echo)
            
    print("Клиент отключился")


python
import socket

HOST = "10.90.14.20"  # IP адрес сервера (замените на свой)
PORT = 65432

print("Echo клиент")
print("Введите 'exit' для выхода\n")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    print(f"Подключено к серверу {HOST}:{PORT}\n")
    
    while True:
        message = input("Введите сообщение: ").strip()
        
        if message.lower() == "exit":
            print("Завершение работы")
            break
            
        if not message:
            print("Сообщение не может быть пустым")
            continue
        
        s.sendall(message.encode('utf-8'))
        data = s.recv(1024)
        print(f"Ответ от сервера: {data.decode('utf-8')}\n")
