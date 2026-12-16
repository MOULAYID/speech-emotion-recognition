import os
import random
import re
import sqlite3
import threading

try:
    import MySQLdb
except ImportError:
    MySQLdb = None


class db(object):
    """Database wrapper supporting MySQL with automatic SQLite fallback."""

    def __init__(self):
        self.__db__ = None
        self._backend = None
        self._lock = threading.Lock()

        if MySQLdb is not None and os.environ.get("USE_MYSQL") == "1":
            try:
                self.__db__ = MySQLdb.connect(
                    host=os.environ.get("MYSQL_HOST", "localhost"),
                    user=os.environ.get("MYSQL_USER", "admin"),
                    passwd=os.environ.get("MYSQL_PASSWORD", ""),
                    db=os.environ.get("MYSQL_DB", "memo"),
                )
                self._backend = "mysql"
                return
            except Exception:
                self.__db__ = None

        base_dir = os.path.dirname(os.path.abspath(__file__))
        db_path = os.environ.get("SQLITE_DB_PATH", os.path.join(base_dir, "memo.db"))
        sql_dump_path = os.path.join(os.path.dirname(base_dir), "movies.sql")

        conn = sqlite3.connect(db_path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.create_function("RAND", 0, random.random)
        self.__db__ = conn
        self._backend = "sqlite"
        self._init_sqlite(sql_dump_path)

    def _init_sqlite(self, sql_dump_path):
        with self._lock:
            cur = self.__db__.cursor()
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS movies (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    year INTEGER NOT NULL,
                    rate INTEGER NOT NULL,
                    poster TEXT NOT NULL,
                    poster_big TEXT NOT NULL,
                    description TEXT NOT NULL,
                    quality TEXT NOT NULL,
                    ranke TEXT NOT NULL,
                    type TEXT NOT NULL
                )
                """
            )
            count = cur.execute("SELECT COUNT(*) FROM movies").fetchone()[0]
            if count == 0 and os.path.isfile(sql_dump_path):
                with open(sql_dump_path, "r", encoding="utf-8") as fh:
                    dump_sql = fh.read()
                match = re.search(r"INSERT INTO `movies`.*?;\s*$", dump_sql, re.DOTALL | re.MULTILINE)
                if match:
                    # Convert MySQL escaped apostrophes (\') to SQLite ('')
                    insert_stmt = match.group(0).replace("\\'", "''")
                    cur.execute(insert_stmt)
            self.__db__.commit()

    def query(self, query_string, params=()):
        print("executing: ", query_string)
        with self._lock:
            if self._backend == "mysql":
                cur = self.__db__.cursor(cursorclass=MySQLdb.cursors.DictCursor)
                cur.execute(query_string, params)
                return list(cur.fetchall())

            cur = self.__db__.cursor()
            cur.execute(query_string, params)
            return [dict(row) for row in cur.fetchall()]

    def close(self):
        with self._lock:
            if self.__db__ is not None:
                self.__db__.close()
                self.__db__ = None
