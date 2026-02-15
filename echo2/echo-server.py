import socket
import threading

HOST = "0.0.0.0"
PORT = 65432

clients = []  

def handle_client(conn, addr):
    """Обрабатывает соединение с одним клиентом"""
    print(f"[НОВОЕ ПОДКЛЮЧЕНИЕ] {addr} подключился")
    clients.append(conn)
    
    try:
        while True:
            data = conn.recv(1024)
            
            if not data:
                print(f"[ОТКЛЮЧЕНИЕ] {addr} отключился")
                break
                
            message = data.decode().strip()
            print(f"[{addr}] {message}")
            
            
            response = f"Server received: {message}"
            conn.sendall(response.encode())
            
            
            if message.lower() == "exit":
                conn.sendall(b"Goodbye!")
                print(f"[ЗАКРЫТИЕ] {addr} завершил соединение")
                break
                
    except ConnectionResetError:
        print(f"[ОШИБКА] {addr} разорвал соединение")
    finally:
        clients.remove(conn)
        conn.close()
        print(f"[АКТИВНЫЕ КЛИЕНТЫ] {len(clients)}")

def start_server():
    """Запускает сервер и принимает подключения"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"[ЗАПУСК] Сервер слушает на {HOST}:{PORT}")
        
        while True:
            conn, addr = s.accept()
            
            thread = threading.Thread(target=handle_client, args=(conn, addr))
            thread.daemon = True
            thread.start()
            print(f"[АКТИВНЫЕ ПОТОКИ] {threading.active_count() - 1}")

if name == "main":
    start_server()
