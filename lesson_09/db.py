import os

from sqlalchemy import MetaData, Table, create_engine
from sqlalchemy.engine import URL


password = os.getenv("DB_PASSWORD")

if not password:
    raise RuntimeError("Переменная окружения DB_PASSWORD не установлена")

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password=password,
    host="localhost",
    port=5432,
    database="postgres"
)

engine = create_engine(connection_url)

metadata = MetaData()

subject = Table(
    "subject",
    metadata,
    autoload_with=engine
)
