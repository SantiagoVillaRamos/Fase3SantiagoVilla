"""
Módulo Login — Pantalla de inicio de sesión.
Capa: Presentación (Arquitectura en 3 Capas).
"""

import tkinter as tk
from tkinter import messagebox

# ─── Constantes del sistema ─────────────────────────────────
CONTRASENA_VALIDA = "Caja"
NOMBRE_CURSO = "Estructuras de Datos"
NOMBRE_ESTUDIANTE = "Santiago Villa"
NUMERO_GRUPO = "301305"   # <- Reemplazar con el número real del grupo

# ─── Paleta de colores ───────────────────────────────────────
COLOR_PRIMARIO       = "#1565C0"
COLOR_PRIMARIO_OSC   = "#0D47A1"
COLOR_ACENTO         = "#90CAF9"
COLOR_FONDO          = "#E3F2FD"
COLOR_BLANCO         = "#FFFFFF"
COLOR_ERROR          = "#E53935"

# ─── Tipografías ─────────────────────────────────────────────
F_TITULO   = ("Segoe UI", 20, "bold")
F_SUBTIT   = ("Segoe UI", 10)
F_NORMAL   = ("Segoe UI", 10)
F_BOTON    = ("Segoe UI", 10, "bold")
F_LABEL    = ("Segoe UI", 10, "bold")


class LoginApp:
    """Ventana de Login para el Sistema de Control de Afiliados — Compensándote."""

    def __init__(self):
        self.ventanaLogin = tk.Tk()
        self.ventanaLogin.title("Login - Compensándote")
        self.ventanaLogin.resizable(False, False)
        self.ventanaLogin.configure(bg=COLOR_FONDO)
        self._centrarVentana(420, 500)
        self._construirMenu()
        self._construirEncabezado()
        self._construirFormulario()
        self._construirBotones()

    # ─── Posición y layout ───────────────────────────────────
    def _centrarVentana(self, ancho: int, alto: int):
        pw = self.ventanaLogin.winfo_screenwidth()
        ph = self.ventanaLogin.winfo_screenheight()
        x = (pw // 2) - (ancho // 2)
        y = (ph // 2) - (alto // 2)
        self.ventanaLogin.geometry(f"{ancho}x{alto}+{x}+{y}")

    def _construirMenu(self):
        """Menú superior con opción Acerca de."""
        menuBar   = tk.Menu(self.ventanaLogin)
        menuAcerca = tk.Menu(menuBar, tearoff=0)
        menuAcerca.add_command(label="Acerca de", command=self._mostrarAcercaDe)
        menuBar.add_cascade(label="Acerca de", menu=menuAcerca)
        self.ventanaLogin.config(menu=menuBar)

    def _construirEncabezado(self):
        """Panel azul superior con ícono y título."""
        frameEnc = tk.Frame(self.ventanaLogin, bg=COLOR_PRIMARIO, height=155)
        frameEnc.pack(fill=tk.X)
        frameEnc.pack_propagate(False)

        tk.Label(frameEnc, text="🏢", font=("Segoe UI", 38),
                 bg=COLOR_PRIMARIO, fg=COLOR_BLANCO).pack(pady=(18, 2))
        tk.Label(frameEnc, text="Compensándote", font=F_TITULO,
                 bg=COLOR_PRIMARIO, fg=COLOR_BLANCO).pack()
        tk.Label(frameEnc, text="Caja de Compensación Familiar", font=F_SUBTIT,
                 bg=COLOR_PRIMARIO, fg=COLOR_ACENTO).pack()

    def _construirFormulario(self):
        """Panel central con el campo de contraseña."""
        frameFrm = tk.Frame(self.ventanaLogin, bg=COLOR_BLANCO)
        frameFrm.pack(fill=tk.BOTH, expand=True, padx=35, pady=22)

        tk.Label(frameFrm, text="Bienvenido", font=("Segoe UI", 15, "bold"),
                 bg=COLOR_BLANCO, fg="#212121").pack(pady=(18, 4))
        tk.Label(frameFrm, text="Ingrese su contraseña para continuar",
                 font=F_NORMAL, bg=COLOR_BLANCO, fg="#757575").pack(pady=(0, 20))

        tk.Label(frameFrm, text="Contraseña:", font=F_LABEL,
                 bg=COLOR_BLANCO, fg="#212121", anchor="w").pack(fill=tk.X, padx=8)

        self.entryContrasena = tk.Entry(
            frameFrm, show="*", font=F_NORMAL, relief=tk.FLAT,
            highlightthickness=1, highlightbackground="#BDBDBD",
            highlightcolor=COLOR_PRIMARIO, bd=0
        )
        self.entryContrasena.pack(fill=tk.X, padx=8, pady=(4, 0), ipady=9)
        self.entryContrasena.bind("<Return>", lambda e: self._validarContrasena())
        self.entryContrasena.focus()

    def _construirBotones(self):
        """Panel inferior con botones Ingresar y Salir."""
        frameBtns = tk.Frame(self.ventanaLogin, bg=COLOR_FONDO)
        frameBtns.pack(fill=tk.X, padx=35, pady=18)

        tk.Button(
            frameBtns, text="Ingresar", font=F_BOTON,
            bg=COLOR_PRIMARIO, fg=COLOR_BLANCO, relief=tk.FLAT,
            padx=20, pady=9, cursor="hand2",
            activebackground=COLOR_PRIMARIO_OSC, activeforeground=COLOR_BLANCO,
            command=self._validarContrasena
        ).pack(fill=tk.X, pady=(0, 8))

        tk.Button(
            frameBtns, text="Salir", font=F_BOTON,
            bg=COLOR_ERROR, fg=COLOR_BLANCO, relief=tk.FLAT,
            padx=20, pady=9, cursor="hand2",
            activebackground="#B71C1C", activeforeground=COLOR_BLANCO,
            command=self.ventanaLogin.destroy
        ).pack(fill=tk.X)

    # ─── Acciones ────────────────────────────────────────────
    def _validarContrasena(self):
        """Verifica la contraseña; si es correcta abre el formulario principal."""
        clave = self.entryContrasena.get()
        if clave == CONTRASENA_VALIDA:
            self.ventanaLogin.destroy()
            from main_form import FormularioPrincipal
            FormularioPrincipal().ejecutar()
        else:
            messagebox.showerror(
                "Acceso Denegado",
                "Contraseña incorrecta. Intente de nuevo.",
                parent=self.ventanaLogin
            )
            self.entryContrasena.delete(0, tk.END)
            self.entryContrasena.focus()

    def _mostrarAcercaDe(self):
        """Muestra el cuadro de diálogo con información del autor."""
        messagebox.showinfo(
            "Acerca de",
            f"Curso: {NOMBRE_CURSO}\n"
            f"Estudiante: {NOMBRE_ESTUDIANTE}\n"
            f"Grupo colaborativo: {NUMERO_GRUPO}",
            parent=self.ventanaLogin
        )

    def ejecutar(self):
        """Inicia el loop principal de la ventana de Login."""
        self.ventanaLogin.mainloop()
