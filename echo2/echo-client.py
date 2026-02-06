import socket

HOST = "10.90.14.20"  # Замените на IP сервера
PORT = 65432

def main():
    print("Клиент подключения к серверу")
    print("Введите 'выход' для завершения")
    print("Доступные команды: привет, время, дата, помощь, эхо [текст]\n")
    
    while True:
        # Запрашиваем ввод от пользователя
        user_input = input("Введите запрос: ").strip()
        
        if user_input.lower() == "выход":
            print("Завершение работы клиента")
            break
        
        if not user_input:
            print("Запрос не может быть пустым")
            continue
        
        # Подключаемся к серверу
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.connect((HOST, PORT))
                
                # Отправляем запрос
                s.sendall(user_input.encode('utf-8'))
                
                # Получаем ответ
                data = s.recv(1024)
                
                # Выводим ответ
                print(f"Ответ от сервера: {data.decode('utf-8')}\n")
                
        except ConnectionRefusedError:
            print("Не удалось подключиться к серверу. Убедитесь, что сервер запущен.")
            break
        except Exception as e:
            print(f"Произошла ошибка: {e}")
            break

if __name__ == "__main__":
    main()