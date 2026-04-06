# Luxe Charme — Django-версія

## Локальний запуск (PyCharm / ваш комп'ютер)

### 1. Встановіть Python 3.11+
Завантажте з [python.org](https://python.org)

### 2. Встановіть залежності
```bash
# Відкрийте термінал у папці проекту
pip install -r requirements.txt
```

### 3. Налаштуйте .env
```bash
# Скопіюйте приклад
cp .env.example .env
# Відредагуйте .env — змініть SECRET_KEY на власний
```

### 4. Міграції та заповнення БД
```bash
python manage.py makemigrations
python manage.py migrate
python seed_data.py
```

### 5. Запустіть сервер
```bash
python manage.py runserver
```
Сайт доступний за адресою: http://127.0.0.1:8000

---

## Деплой на PythonAnywhere

### 1. Зареєструйтесь на pythonanywhere.com

### 2. Завантажте проект
- Відкрийте **Files** → завантажте ZIP архів
- Або через **Bash console**: `git clone <ваш репозиторій>`

### 3. Встановіть залежності у Bash console
```bash
cd luxe-charme-django
pip3.11 install --user -r requirements.txt
```

### 4. Налаштуйте .env для продакшену
```
SECRET_KEY=ваш-секретний-ключ-мінімум-50-символів
DEBUG=False
ALLOWED_HOSTS=yourusername.pythonanywhere.com
```
Згенерувати SECRET_KEY: `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`

### 5. Міграції
```bash
python manage.py migrate
python seed_data.py
python manage.py collectstatic --noinput
```

### 6. Налаштуйте Web App
- **Web** tab → **Add a new web app**
- Виберіть **Manual configuration** → **Python 3.11**
- **Source code**: /home/yourusername/luxe-charme-django
- **Working directory**: /home/yourusername/luxe-charme-django

### 7. WSGI файл
Відкрийте WSGI configuration file і замініть вміст на:
```python
import sys
import os
from decouple import config

path = '/home/yourusername/luxe-charme-django'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

### 8. Static files
У розділі **Static files** додайте:
- URL: `/static/`  →  Directory: `/home/yourusername/luxe-charme-django/staticfiles`
- URL: `/media/`   →  Directory: `/home/yourusername/luxe-charme-django/media`

### 9. Перезапустіть сайт
Натисніть **Reload** у Web tab.

---

## Кредентіали
| Роль             | Логін    | Пароль    | URL              |
|------------------|----------|-----------|------------------|
| Django Admin     | admin    | admin123  | /admin/          |
| Майстер 1        | olena    | master123 | /accounts/login/ |
| Майстер 2        | maria    | master123 | /accounts/login/ |
| Майстер 3        | anna     | master123 | /accounts/login/ |
| Майстер 4        | kateryna | master123 | /accounts/login/ |

> **Важливо**: Змініть паролі після першого входу!
