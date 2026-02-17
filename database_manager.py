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
<<<<<<< HEAD
        """Inicializa la estructura de la base de datos y realiza migraciones si es necesario."""
=======
        """Inicializa la estructura de la base de datos."""
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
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
<<<<<<< HEAD
                respuesta_correcta TEXT, -- Nueva columna para la clave de respuesta
=======
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
                FOREIGN KEY (objetivo_id) REFERENCES objetivos (id)
            )"""
        ]
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            for query in queries:
                cursor.execute(query)
<<<<<<< HEAD
            
            # Migración: Verificar si existe la columna respuesta_correcta, si no, agregarla
            cursor.execute("PRAGMA table_info(preguntas)")
            columns = [info[1] for info in cursor.fetchall()]
            if 'respuesta_correcta' not in columns:
                print("DEBUG: Migrando base de datos... Añadiendo columna respuesta_correcta")
                cursor.execute("ALTER TABLE preguntas ADD COLUMN respuesta_correcta TEXT")
            
=======
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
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
<<<<<<< HEAD
        return self.consultar("SELECT id, nombre FROM asignaturas ORDER BY nombre")
=======
        return self.consultar("SELECT id, nombre FROM asignaturas")
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c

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
<<<<<<< HEAD
        return self.consultar("SELECT id, asignatura_id, nombre FROM objetivos WHERE asignatura_id = ? ORDER BY nombre", (asig_id,))

    def agregar_pregunta(self, objetivo_id, parcial, tipo, enunciado, img_enunciado, opciones, respuesta_correcta=None):
        """
        Inserta la pregunta incluyendo la respuesta correcta.
=======
        return self.consultar("SELECT id, asignatura_id, nombre FROM objetivos WHERE asignatura_id = ?", (asig_id,))

    def agregar_pregunta(self, objetivo_id, parcial, tipo, enunciado, img_enunciado, opciones):
        """
        Inserta la pregunta. SI ESTA FUNCIÓN NO SE EJECUTA, NO HABRÁ DATOS.
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
        """
        opciones_json = json.dumps(opciones)
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("BEGIN TRANSACTION")
            query = """INSERT INTO preguntas 
<<<<<<< HEAD
                       (objetivo_id, parcial, tipo_pregunta, enunciado, path_imagen_enunciado, opciones_json, respuesta_correcta) 
                       VALUES (?, ?, ?, ?, ?, ?, ?)"""
            cursor.execute(query, (objetivo_id, parcial, tipo, enunciado, img_enunciado, opciones_json, respuesta_correcta))
=======
                       (objetivo_id, parcial, tipo_pregunta, enunciado, path_imagen_enunciado, opciones_json) 
                       VALUES (?, ?, ?, ?, ?, ?)"""
            cursor.execute(query, (objetivo_id, parcial, tipo, enunciado, img_enunciado, opciones_json))
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
            cursor.execute("COMMIT")
            nuevo_id = cursor.lastrowid
            print(f"--- CONFIRMACIÓN FÍSICA ---")
            print(f"ID Pregunta generada: {nuevo_id}")
<<<<<<< HEAD
            print(f"Respuesta Correcta: {respuesta_correcta}")
=======
            print(f"Objetivo ID: {objetivo_id}")
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
            print(f"---------------------------")
            return nuevo_id
        except Exception as e:
            cursor.execute("ROLLBACK")
            print(f"DEBUG ERROR EN PREGUNTA: {e}")
            raise e
        finally:
<<<<<<< HEAD
            conn.close()

    # --- NUEVOS MÉTODOS PARA LA FASE 2 (BIBLIOTECA) ---

    def obtener_conteo_total(self):
        """Retorna el número total de preguntas."""
        res = self.consultar("SELECT COUNT(*) FROM preguntas")
        return res[0][0] if res else 0

    def obtener_inventario_por_asignatura(self):
        """Retorna una lista de tuplas (Asignatura, Cantidad) para el desglose."""
        query = """
            SELECT a.nombre, COUNT(p.id)
            FROM asignaturas a
            LEFT JOIN objetivos o ON a.id = o.asignatura_id
            LEFT JOIN preguntas p ON o.id = p.objetivo_id
            GROUP BY a.nombre
        """
        return self.consultar(query)

    def buscar_preguntas(self, asig_id=None, obj_id=None):
        """
        Busca preguntas filtrando por asignatura y/o objetivo.
        Retorna datos resumidos para la tabla.
        """
        query = """
            SELECT p.id, a.nombre, o.nombre, p.tipo_pregunta, p.enunciado
            FROM preguntas p
            JOIN objetivos o ON p.objetivo_id = o.id
            JOIN asignaturas a ON o.asignatura_id = a.id
            WHERE 1=1
        """
        params = []
        if asig_id:
            query += " AND a.id = ?"
            params.append(asig_id)
        if obj_id:
            query += " AND o.id = ?"
            params.append(obj_id)
        
        query += " ORDER BY p.id DESC"
        return self.consultar(query, tuple(params))
    
    def obtener_pregunta_por_id(self, p_id):
        """Obtiene todos los datos de una pregunta específica para editarla."""
        # Nota: recuperamos también respuesta_correcta y opciones_json
        query = """
            SELECT p.id, a.nombre, o.nombre, p.parcial, p.tipo_pregunta, 
                   p.enunciado, p.path_imagen_enunciado, p.opciones_json, p.respuesta_correcta
            FROM preguntas p
            JOIN objetivos o ON p.objetivo_id = o.id
            JOIN asignaturas a ON o.asignatura_id = a.id
            WHERE p.id = ?
        """
        res = self.consultar(query, (p_id,))
        return res[0] if res else None
=======
            conn.close()
>>>>>>> 2b24a9a7684f1b39059427ddbaa976530c6e032c
