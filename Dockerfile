FROM python:3.12-slim

# Робоча директорія в контейнері (можеш змінити на своє прізвище)
WORKDIR /kotigoroh

# Копіюємо всі файли у контейнер
COPY . .

# Встановлюємо лише стару версію googletrans (для gtrans3)
RUN pip install googletrans==3.1.0a0

# Команда, яка виконається при запуску контейнера
CMD ["python", "gtrans3.py"]