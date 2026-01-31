import os
import json
import subprocess
from datetime import datetime

# ============================================================
# DASHBOARD - Adaptación personal (gestión de tareas/proyectos)
# Cambios realizados:
# - Se añadió un Gestor de Tareas con persistencia en JSON.
# - Se mejoró la ejecución de scripts (misma consola en Windows).
# - Se añadieron opciones rápidas para listar unidades y scripts.
# ============================================================

def ruta_archivo_tareas():
    """Archivo JSON para guardar tareas en la misma carpeta del Dashboard.py."""
    ruta_base = os.path.dirname(__file__)
    return os.path.join(ruta_base, "tareas_poo.json")

def cargar_tareas():
    """Carga tareas desde JSON. Si no existe, devuelve lista vacía."""
    ruta = ruta_archivo_tareas()
    if not os.path.exists(ruta):
        return []
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        # Si el archivo está corrupto, evitamos que el programa se caiga
        return []

def guardar_tareas(tareas):
    """Guarda tareas en JSON."""
    ruta = ruta_archivo_tareas()
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(tareas, f, ensure_ascii=False, indent=2)

def generar_id(tareas):
    """Genera un ID incremental simple."""
    if not tareas:
        return 1
    return max(t["id"] for t in tareas) + 1

def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")

# ------------------------- TAREAS ----------------------------

def agregar_tarea():
    tareas = cargar_tareas()
    limpiar_pantalla()
    print("=== AGREGAR TAREA ===\n")

    titulo = input("Título de la tarea: ")
    unidad = input("Unidad (Unidad 1 / Unidad 2): ")
    prioridad = input("Prioridad (Alta / Media / Baja): ")

    tarea = {
        "id": generar_id(tareas),
        "titulo": titulo,
        "unidad": unidad,
        "prioridad": prioridad,
        "estado": "pendiente"
    }

    tareas.append(tarea)
    guardar_tareas(tareas)

    input("Tarea agregada correctamente. Enter para continuar...")


def ver_tareas():
    tareas = cargar_tareas()
    limpiar_pantalla()
    print("=== LISTA DE TAREAS ===\n")

    if not tareas:
        input("No hay tareas registradas. Enter para volver...")
        return

    # Orden: pendientes primero, luego completadas; por fecha entrega si existe
    def clave_orden(t):
        estado = 1 if t["estado"] == "hecho" else 0
        fecha = t.get("fecha_entrega") or "9999-12-31"
        return (estado, fecha)

    tareas_ordenadas = sorted(tareas, key=clave_orden)

    for t in tareas_ordenadas:
        estado =  "HECHO" if t["estado"] == "hecho" else "⏳ PENDIENTE"
