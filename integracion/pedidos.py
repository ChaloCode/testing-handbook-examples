import sqlite3
from contextlib import closing


def registrar(ruta, importe):
    envio = 0 if importe >= 10000 else 500
    with closing(sqlite3.connect(ruta)) as db, db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS pedidos (
                numero INTEGER PRIMARY KEY,
                importe INTEGER NOT NULL,
                envio INTEGER NOT NULL DEFAULT 500
            )
        """)
        pedido = db.execute(
            "INSERT INTO pedidos (importe, envio) VALUES (?, ?)", (importe, envio)
        )
        return pedido.lastrowid
