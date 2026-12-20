from flask import Flask
import datetime

# Инициализация приложения Flask
app = Flask(__name__)

# Маршрут для главной страницы
@app.route('/')
def hello():
    # Получаем текущее время сервера
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"<h1>Hello DevOps!</h1><p>Текущее время сервера: {now}</p>"

if __name__ == '__main__':
    # Запуск сервера на всех доступных интерфейсах (важно для Docker) на порту 5000
    app.run(host='0.0.0.0', port=5000)