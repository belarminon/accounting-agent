import json
import os
import sqlite3
from datetime import datetime, timezone

DB_PATH = os.getenv("DB_PATH", "data/accounting_audit.db")

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS lancamentos_auditoria (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp_utc TEXT NOT NULL,
                historico TEXT NOT NULL,
                justificativa TEXT NOT NULL,
                debitos_json TEXT NOT NULL,
                creditos_json TEXT NOT NULL,
                total_debito REAL NOT NULL,
                total_credito REAL NOT NULL
            )
        """)
        conn.commit()

def salvar_lancamento_auditoria(
    historico: str,
    justificativa: str,
    debitos: list[dict],
    creditos: list[dict],
    total_debito: float,
    total_credito: float
) -> int:
    init_db()
    timestamp = datetime.now(timezone.utc).isoformat()
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(
            """
            INSERT INTO lancamentos_auditoria (
                timestamp_utc, historico, justificativa,
                debitos_json, creditos_json, total_debito, total_credito
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                timestamp,
                historico,
                justificativa,
                json.dumps(debitos, ensure_ascii=False),
                json.dumps(creditos, ensure_ascii=False),
                round(total_debito, 2),
                round(total_credito, 2),
            ),
        )
        conn.commit()
        return cursor.lastrowid