import sys
import os

# Добавляем корневую директорию проекта в путь поиска модулей
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import app

def test_home_page():
    # Создаем тестовый клиент Flask
    tester = app.test_client()
    
    # Эмулируем GET-запрос на главную страницу
    response = tester.get('/', content_type='text/html')
    
    # Проверка 1: HTTP-код ответа должен быть 200 (ОК)
    assert response.status_code == 200
    
    # Проверка 2: В теле ответа должен присутствовать текст "Hello DevOps!"
    assert b"Hello DevOps!" in response.data