import sqlite3
import os
import json

class DatabaseManager:
    """
    Gestor de base de datos para el Banco de Matemáticas.
    Optimizado para asegurar la persistencia y compatibilidad con la interfaz.
    """
    def __init__(self, db_path):
        # Convertimos a ruta absoluta para asegurar que el archivo se cree en la carpeta correcta
        self.db_path = os.path.abspath(db_path)
        print(f"DEBUG: Iniciando base de datos en: {self.db_path}")
        self._create_tables()

    def _get_connection(self):
        """
        Establece una conexión con la base de datos SQLite.
        Se deshabilita el autocommit de Python para control manual total.
        """
        conn = sqlite3.connect(self.db_path, isolation_level=None)
        conn.execute('PRAGMA journal_mode=WAL;')
        conn.execute('PRAGMA synchronous=NORMAL;')
        return conn

    def consultar(self, consulta, params=()):
        """Método genérico para realizar consultas SELECT."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(consulta, params)
            return cursor.fetchall()

    def _create_tables(self):
        """Inicializa la estructura de la base de datos."""
        queries = [
            """CREATE TABLE IF NOT EXISTS asignaturas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL UNIQUE
            )""",
            """CREATE TABLE IF NOT EXISTS objetivos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                asignatura_id INTEGER,
                nombre TEXT NOT NULL,
                FOREIGN KEY (asignatura_id) REFERENCES asignaturas (id)
            )""",
            """CREATE TABLE IF NOT EXISTS preguntas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                objetivo_id INTEGER,
                parcial TEXT,
                tipo_pregunta TEXT,
                enunciado TEXT,
                path_imagen_enunciado TEXT,
                opciones_json TEXT,
                FOREIGN KEY (objetivo_id) REFERENCES objetivos (id)
            )"""
        ]
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            for query in queries:
                cursor.execute(query)
            print("DEBUG: Tablas verificadas/creadas correctamente.")
        finally:
            conn.close()

    def agregar_asignatura(self, nombre):
        """Inserta una nueva asignatura y retorna su ID."""
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("BEGIN TRANSACTION")
            cursor.execute("INSERT OR IGNORE INTO asignaturas (nombre) VALUES (?)", (nombre,))
            cursor.execute("COMMIT")
            res = cursor.execute("SELECT id FROM asignaturas WHERE nombre = ?", (nombre,)).fetchone()
            print(f"DEBUG: Asignatura '{nombre}' procesada. ID: {res[0]}")
            return res[0] if res else None
        except Exception as e:
            cursor.execute("ROLLBACK")
            print(f"DEBUG ERROR: {e}")
            raise e
        finally:
            conn.close()

    def obtener_asignaturas(self):
        return self.consultar("SELECT id, nombre FROM asignaturas")

    def agregar_objetivo(self, asig_id, nombre):
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("BEGIN TRANSACTION")
            cursor.execute("INSERT INTO objetivos (asignatura_id, nombre) VALUES (?, ?)", (asig_id, nombre))
            cursor.execute("COMMIT")
            print(f"DEBUG: Objetivo '{nombre}' guardado para asignatura ID {asig_id}")
            return cursor.lastrowid
        except Exception as e:
            cursor.execute("ROLLBACK")
            print(f"DEBUG ERROR: {e}")
            raise e
        finally:
            conn.close()

    def obtener_objetivos_por_asignatura(self, asig_id):
        return self.consultar("SELECT id, asignatura_id, nombre FROM objetivos WHERE asignatura_id = ?", (asig_id,))

    def agregar_pregunta(self, objetivo_id, parcial, tipo, enunciado, img_enunciado, opciones):
        """
        Inserta la pregunta. SI ESTA FUNCIÓN NO SE EJECUTA, NO HABRÁ DATOS.
        """
        opciones_json = json.dumps(opciones)
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("BEGIN TRANSACTION")
            query = """INSERT INTO preguntas 
                       (objetivo_id, parcial, tipo_pregunta, enunciado, path_imagen_enunciado, opciones_json) 
                       VALUES (?, ?, ?, ?, ?, ?)"""
            cursor.execute(query, (objetivo_id, parcial, tipo, enunciado, img_enunciado, opciones_json))
            cursor.execute("COMMIT")
            nuevo_id = cursor.lastrowid
            print(f"--- CONFIRMACIÓN FÍSICA ---")
            print(f"ID Pregunta generada: {nuevo_id}")
            print(f"Objetivo ID: {objetivo_id}")
            print(f"---------------------------")
            return nuevo_id
        except Exception as e:
            cursor.execute("ROLLBACK")
            print(f"DEBUG ERROR EN PREGUNTA: {e}")
            raise e
        finally:
            conn.close()