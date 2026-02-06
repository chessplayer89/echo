import socket

HOST = "0.0.0.0"
PORT = 65432

def process_request(request):
    """Обработка запроса и формирование ответа"""
    request_str = request.decode('utf-8').strip()
    
    # Примеры обработки различных запросов
    if request_str.lower() == "привет":
        return b"Здравствуйте! Чем могу помочь?"
    elif request_str.lower() == "время":
        import datetime
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        return f"Текущее время: {current_time}".encode('utf-8')
    elif request_str.lower() == "дата":
        import datetime
        current_date = datetime.datetime.now().strftime("%d.%m.%Y")
        return f"Сегодня: {current_date}".encode('utf-8')
    elif request_str.lower() == "помощь":
        return b"Доступные команды: привет, время, дата, помощь, эхо [текст]"
    elif request_str.lower().startswith("эхо"):
        text = request_str[3:].strip()
        if text:
            return f"Эхо: {text}".encode('utf-8')
        else:
            return b"Эхо: что?"
    else:
        return f"Неизвестная команда: {request_str}".encode('utf-8')

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Сервер запущен на {HOST}:{PORT}")
    
    while True:
        conn, addr = s.accept()
        with conn:
            print(f"Подключен клиент: {addr}")
            while True:
                data = conn.recv(1024)
                if not data:
                    print(f"Клиент {addr} отключился")
                    break
                
                print(f"Получен запрос от {addr}: {data.decode('utf-8')}")
                
                # Обрабатываем запрос
                response = process_request(data)
                
                # Отправляем ответ
                conn.sendall(response)
                print(f"Отправлен ответ: {response.decode('utf-8')}")