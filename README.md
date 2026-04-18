# 🏢 Fase3SantiagoVilla — Caja Compensándote

Sistema de Control de Afiliados para la Caja de Compensación Familiar **"Compensándote"**.

Aplicación de escritorio desarrollada en **Python 3** con interfaz gráfica **tkinter**, que permite registrar afiliados, calcular tarifas de afiliación y gestionar los registros mediante tres estructuras de datos lineales: **Pila**, **Cola** y **Lista**.

---

## 📋 Requisitos

- Python 3.10+
- `tkcalendar` (única dependencia externa)

```bash
pip install tkcalendar
```

## 🚀 Ejecución

```bash
python3 main.py
```

**Contraseña de acceso:** `Caja`

---

## 📁 Estructura del Proyecto

```
Fase3SantiagoVilla/
├── main.py          # Punto de entrada
├── login.py         # Pantalla de Login (autenticación)
├── main_form.py     # Formulario principal (Control de Afiliados)
├── modelo.py        # Clase EstructuraDatosAfiliado + GestorEstructuras
├── logica.py        # Lógica de cálculo de tarifas y reportes
└── README.md        # Este archivo
```

## 🏗️ Arquitectura

**Estilo:** Capas (3-Layer) + MVC simplificado

| Capa | Archivo(s) | Responsabilidad |
|---|---|---|
| Presentación | `login.py`, `main_form.py` | Interfaz gráfica (View + Controller) |
| Lógica de Negocio | `logica.py` | Cálculo de tarifas y reportes |
| Modelo de Datos | `modelo.py` | Clase de afiliado + Pila/Cola/Lista |

## ⚙️ Funcionalidades

- ✅ Login con contraseña enmascarada y botón "Acerca de"
- ✅ Registro de afiliados con validación por tipo de dato
- ✅ Cálculo automático de tarifa (según ingresos, modalidad y servicio)
- ✅ Gestión de Pila (LIFO), Cola (FIFO) y Lista
- ✅ Treeview para visualización de registros por estructura
- ✅ Reportes: suma de tarifas (Pila) | conteo (Cola) | promedio ingresos (Lista)
- ✅ Eliminación con confirmación y búsqueda por ID (Lista)

---

## 👤 Autor

**Santiago Villa**  
Estructuras de Datos — UNAD, Quinto Semestre  
Grupo colaborativo: 301305  
Abril 2026
