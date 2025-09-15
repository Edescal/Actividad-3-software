# Contador de Líneas de Código  

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)

Programa desarrollado como parte de la práctica de **Gestión de Proyectos de Software** de la carrera de **Ingeniería en Sistemas Computacionales** en el Instituto Tecnológico Superior Progreso.

El objetivo principal es **contar las líneas de código, comentarios y líneas en blanco** de proyectos futuros, aplicando buenas prácticas de programación y validación con pruebas unitarias.  

---

##  Objetivo  

> Desarrollar una aplicación para contar las líneas de código de cualquier código fuente.  

---

## ⚙️ Funcionalidades  

La aplicación permite:  

1. **Selección de módulos (directorios):**  
   Escaneo de directorios completos y subdirectorios.  

2. **Selección de manejo de archivos (extensiones):**  
   Soporta extensiones como `.py`, `.html`, `.css`, `.cs`, `.js`, `.txt` (configurable).  

3. **Contador de líneas comentadas, de código y vacías:**  
   Diferencia entre comentarios de una sola línea y multilínea.  

4. **Validación con pruebas unitarias:**  
   Se implementaron pruebas automáticas con `unittest` para verificar la correcta clasificación de líneas.  

---

## 📂 Estructura del Proyecto  

```bash
.
├── contador.py        # Módulo principal con las funciones de conteo
├── test_lineas.py     # Pruebas unitarias
├── entrada.txt        # Archivo de configuración (extensiones, directorios, etc.)
├── gui.txt            # Interfaz gráfica hecha con TKinter
├── README.md          # Este archivo
