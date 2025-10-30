import os
import psycopg2
from psycopg2.extras import RealDictCursor
from .config import config


class DB:
def __init__(self, dsn=None):
self.dsn = dsn or config.DB_URL
self.conn = None


def connect(self):
if self.conn is None:
self.conn = psycopg2.connect(self.dsn)
self.conn.autocommit = True


def execute(self, sql, params=None):
self.connect()
with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
cur.execute(sql, params or ())
try:
return cur.fetchall()
except Exception:
return None


db = DB()
