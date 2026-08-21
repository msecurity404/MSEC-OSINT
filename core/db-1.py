"""
MSEC.URITY - SQLite scan history.
Stores every module run so the operator has an auditable trail.
"""
import sqlite3
import json
import os
import time

DB_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
os.makedirs(DB_DIR, exist_ok=True)
DB_PATH = os.path.join(DB_DIR, "msec_history.db")


def _connect():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            module TEXT,
            target TEXT,
            summary TEXT,
            raw_json TEXT
        )
        """
    )
    conn.commit()
    return conn


def save_scan(module, target, summary, result_dict):
    conn = _connect()
    conn.execute(
        "INSERT INTO scans (timestamp, module, target, summary, raw_json) VALUES (?,?,?,?,?)",
        (
            time.strftime("%Y-%m-%d %H:%M:%S"),
            module,
            target,
            summary,
            json.dumps(result_dict, default=str, ensure_ascii=False),
        ),
    )
    conn.commit()
    conn.close()


def fetch_history(limit=20, target_filter=None):
    conn = _connect()
    cur = conn.cursor()
    if target_filter:
        cur.execute(
            "SELECT id, timestamp, module, target, summary FROM scans "
            "WHERE target LIKE ? ORDER BY id DESC LIMIT ?",
            (f"%{target_filter}%", limit),
        )
    else:
        cur.execute(
            "SELECT id, timestamp, module, target, summary FROM scans ORDER BY id DESC LIMIT ?",
            (limit,),
        )
    rows = cur.fetchall()
    conn.close()
    return rows


def fetch_scan_json(scan_id):
    conn = _connect()
    cur = conn.cursor()
    cur.execute("SELECT raw_json FROM scans WHERE id=?", (scan_id,))
    row = cur.fetchone()
    conn.close()
    if row:
        return json.loads(row[0])
    return None
