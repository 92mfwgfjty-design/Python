from getpass import getpass

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL


password = getpass("Введите пароль PostgreSQL: ")

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password=password,
    host="localhost",
    port=5432,
    database="postgres"
)

engine = create_engine(connection_url)

try:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT current_user, current_database()")
        )
        print("Подключение успешно!")
        print(result.fetchone())
finally:
    engine.dispose()
