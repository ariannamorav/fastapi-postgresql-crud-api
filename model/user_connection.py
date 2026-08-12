import psycopg
from dotenv import load_dotenv
import os

load_dotenv()


class UserConnection:
    conn = None

    def __init__(self):
        try:
            self.conn = psycopg.connect(
                dbname=os.getenv("DB_NAME"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                host=os.getenv("DB_HOST"),
                port=os.getenv("DB_PORT")
            )
            print("Conexión exitosa")
        except psycopg.OperationalError as err:
            print(err)

    def read_all(self):
        with self.conn.cursor() as cur:
            cur.execute("SELECT * FROM users")
            return cur.fetchall()

    def read_one(self, id):
        with self.conn.cursor() as cur:
            cur.execute(
                "SELECT * FROM users WHERE id = %(id)s",
                {"id": id}
            )
            return cur.fetchone()

    def delete(self, id):
        with self.conn.cursor() as cur:
            cur.execute(
                "DELETE FROM users WHERE id = %(id)s",
                {"id": id}
            )
            self.conn.commit()

    def __del__(self):
        if self.conn:
            self.conn.close()

    def write(self, data):
        with self.conn.cursor() as cur:
            cur.execute(
                "INSERT INTO users (name, phone) VALUES (%(name)s, %(phone)s)",
                data
            )
            self.conn.commit()

    def update(self, data):
        with self.conn.cursor() as cur:
            cur.execute(
                "UPDATE users SET name = %(name)s, phone = %(phone)s WHERE id = %(id)s",
                data
            )
            self.conn.commit()