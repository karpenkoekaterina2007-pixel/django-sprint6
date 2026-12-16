# Запуск Блогикума на Windows (Git Bash)

Из корня django-sprint4:

```bash
py -3.12 -m venv venv
source venv/Scripts/activate
python --version
python -m pip install -r requirements.txt
python blogicum/manage.py migrate
python blogicum/manage.py check
python blogicum/manage.py makemigrations --check --dry-run
python -m pytest
python -m flake8 blogicum
python blogicum/manage.py runserver
```

Сайт: http://127.0.0.1:8000/ . Для наполнения базы (необязательно):

```bash
python blogicum/manage.py loaddata db.json
python blogicum/manage.py createsuperuser
```

В админке /admin/ создайте категорию и, при необходимости, местоположение.
Зарегистрируйте двух пользователей. Проверьте создание поста с изображением,
отложенную публикацию, комментарии, редактирование и удаление. Проверьте,
что второй пользователь не может изменять чужие записи. Проверьте пагинацию
на 11 и более опубликованных записях и восстановление пароля по email.
Письма сохраняются в blogicum/sent_emails/.

## Статус проверки

Python-файлы проверены на синтаксис. Готовые шаблоны перенесены без изменения
содержимого. Автотесты, миграции и запуск Django в среде подготовки не выполнены:
Python 3.12 и Django отсутствовали, установка зависимостей блокировалась сетью.
Миграция 0006 написана вручную; проверьте её командами выше. Тесты и версии
зависимостей не менялись. Не публикуйте базу, медиа, письма или секреты.
