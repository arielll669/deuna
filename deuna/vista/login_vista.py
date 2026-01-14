import tkinter as tk
from tkinter import messagebox
from controlador.auth_controlador import AuthControlador

class LoginVista:
    
    def __init__(self, root, on_login_exitoso):
        self.root = root
        self.on_login_exitoso = on_login_exitoso
        self.frame = tk.Frame(root)
        self.crear_widgets()
    
    def crear_widgets(self):
        # Título
        tk.Label(self.frame, text="DEUNA", font=("Arial", 24, "bold")).pack(pady=20)
        tk.Label(self.frame, text="Iniciar Sesión", font=("Arial", 14)).pack(pady=10)
        
        # Cédula
        tk.Label(self.frame, text="Cédula:").pack(pady=5)
        self.entrada_cedula = tk.Entry(self.frame, width=30)
        self.entrada_cedula.pack(pady=5)
        
        # Contraseña
        tk.Label(self.frame, text="Contraseña:").pack(pady=5)
        self.entrada_password = tk.Entry(self.frame, width=30, show="*")
        self.entrada_password.pack(pady=5)
        
        # Botón login
        tk.Button(self.frame, text="Ingresar", command=self.login, width=20, height=2).pack(pady=20)
    
    def login(self):
        cedula = self.entrada_cedula.get().strip()
        password = self.entrada_password.get().strip()
        
        if not cedula or not password:
            messagebox.showerror("Error", "Completa todos los campos")
            return
        
        exito, mensaje = AuthControlador.login(cedula, password)
        
        if exito:
            self.on_login_exitoso()
        else:
            messagebox.showerror("Error", mensaje)  
    
    def mostrar(self):
        self.frame.pack(expand=True)
    
    def ocultar(self):
        self.frame.pack_forget()