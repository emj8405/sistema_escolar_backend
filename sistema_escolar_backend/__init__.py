import os

if not os.getenv("DATABASE_URL"):
    try:
        import pymysql
        pymysql.install_as_MySQLdb()
        # Esta línea registra pymysql con ese alias
        # y evita errores de importación cuando se conecte a MySQL sin mysqlclient.
    except ImportError:
        pass