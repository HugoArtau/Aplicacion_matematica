import pytest
import os
from database_manager import DatabaseManager

# Fixture para crear una base de datos temporal para pruebas
# Esto asegura que cada prueba se ejecute en un entorno limpio
@pytest.fixture
def db_manager(tmp_path):
    db_file = tmp_path / "test_banco.db"
    return DatabaseManager(str(db_file))

def test_creacion_tablas(db_manager):
    """Verifica que las tablas se creen correctamente al inicializar."""
    # Consultamos el esquema de SQLite para verificar la existencia de las tablas
    tables = db_manager.consultar("SELECT name FROM sqlite_master WHERE type='table'")
    table_names = [t[0] for t in tables]
    assert "asignaturas" in table_names
    assert "objetivos" in table_names
    assert "preguntas" in table_names

def test_insertar_asignatura(db_manager):
    """Prueba la inserción y recuperación de una asignatura."""
    db_manager.agregar_asignatura("Matemática I")
    asignaturas = db_manager.obtener_asignaturas()
    assert len(asignaturas) == 1
    assert asignaturas[0][1] == "Matemática I"

def test_relacion_asignatura_objetivo(db_manager):
    """Verifica que los objetivos se vinculen correctamente a las asignaturas (FK)."""
    # 1. Insertamos asignatura
    asig_id = db_manager.agregar_asignatura("Álgebra")
    # 2. Insertamos objetivo vinculado
    db_manager.agregar_objetivo(asig_id, "Resolver ecuaciones lineales")
    
    # 3. Verificamos la recuperación por ID de asignatura
    objetivos = db_manager.obtener_objetivos_por_asignatura(asig_id)
    assert len(objetivos) == 1
    assert objetivos[0][2] == "Resolver ecuaciones lineales"
    assert objetivos[0][1] == asig_id

def test_unicidad_asignatura(db_manager):
    """Verifica que no se dupliquen asignaturas con el mismo nombre."""
    db_manager.agregar_asignatura("Física")
    db_manager.agregar_asignatura("Física")
    asignaturas = db_manager.obtener_asignaturas()
    assert len(asignaturas) == 1