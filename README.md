# 🍽️ Gourmet Pro - Sistema de Gestión de Restaurante
> **Proyecto de Ingeniería de Software | Gestión de la Configuración**

Este proyecto implementa una solución robusta para la gestión de comandas en un restaurante, bajo una arquitectura **Cliente-Servidor** utilizando Python (Flask) y tecnologías web modernas. El enfoque principal es la aplicación de **Líneas Base (Baselines)** para el control de versiones y auditoría de software.

---

## 👤 Información del Estudiante
* **Nombre:** Brayan Herrera
* **Docente:** Helio Ruber López Carreño
* **Asignatura:** Gestión del Software
* **Hito:** Baseline 

---

## 🚀 Características de la Versión
En esta línea base se han implementado mejoras significativas respecto a la versión inicial:

* **Arquitectura Full-Stack:** Integración de Backend en Python con Frontend interactivo.
* **Agrupación Inteligente:** El sistema consolida productos repetidos en una sola línea (ej. *Hamburguesa x3*) optimizando la visualización de la comanda.
* **Gestión de Estado Dinámica:** Permite agregar y restar unidades en tiempo real con actualización automática de totales.
* **Logs de Auditoría:** Registro automático en la terminal del servidor para cada transacción confirmada, facilitando la trazabilidad del ECS (Elemento de Configuración de Software).

---

## 🛠️ Tecnologías Utilizadas
* ![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
* ![Flask](https://img.shields.io/badge/flask-%23000.svg?style=for-the-badge&logo=flask&logoColor=white)
* ![TailwindCSS](https://img.shields.io/badge/tailwindcss-%2338B2AC.svg?style=for-the-badge&logo=tailwind-css&logoColor=white)
* ![Git](https://img.shields.io/badge/git-%23F05033.svg?style=for-the-badge&logo=git&logoColor=white)

---

## 📦 Elementos de Configuración (ECS) Bajo Control

| ID | Componente | Tipo | Función |
| :--- | :--- | :--- | :--- |
| **ECS-01** | `app.py` | Código Fuente | Lógica del servidor, rutas y procesamiento de datos. |
| **ECS-02** | `templates/` | Recursos UI | Interfaz de usuario dinámica y scripts de cliente. |
| **ECS-03** | `Data Master` | Configuración | Catálogo oficial de precios y productos (Baseline git tag -a v2.0 -m "Versión final estable de la línea base para el sistema de restaurante"). |

---

## 🛠️ Instalación y Ejecución en Local / Codespaces

1. **Instalar dependencias:**
   ```bash
   pip install flask