import tkinter as tk
from tkinter import messagebox
from controlador.codigo_controlador import CodigoControlador
from utils.helpers import formatear_dinero

class GenerarCodigoVista:
    
    def __init__(self, root, on_volver):
        self.root = root
        self.on_volver = on_volver
        self.frame = tk.Frame(root)
        self.crear_widgets()
    
    def crear_widgets(self):
        # Título
        tk.Label(self.frame, text="Generar código de cobro", font=("Arial", 18, "bold")).pack(pady=20)
        
        # Frame formulario
        self.frame_form = tk.Frame(self.frame)
        self.frame_form.pack(pady=10)
        
        tk.Label(self.frame_form, text="Monto a cobrar:").pack(pady=5)
        self.entrada_monto = tk.Entry(self.frame_form, width=20, font=("Arial", 14), justify="center")
        self.entrada_monto.pack(pady=5)
        
        tk.Label(self.frame_form, text="Descripción (opcional):").pack(pady=5)
        self.entrada_descripcion = tk.Entry(self.frame_form, width=30)
        self.entrada_descripcion.pack(pady=5)
        
        tk.Button(self.frame_form, text="Generar código", command=self.generar, width=20, height=2).pack(pady=15)
        
        # Frame código generado
        self.frame_resultado = tk.Frame(self.frame)
        
        tk.Label(self.frame_resultado, text="Código generado:", font=("Arial", 12)).pack(pady=5)
        self.label_codigo = tk.Label(self.frame_resultado, text="", font=("Arial", 32, "bold"))
        self.label_codigo.pack(pady=10)
        
        self.label_monto_generado = tk.Label(self.frame_resultado, text="", font=("Arial", 14))
        self.label_monto_generado.pack(pady=5)
        
        self.label_expira = tk.Label(self.frame_resultado, text="", font=("Arial", 10))
        self.label_expira.pack(pady=5)
        
        tk.Button(self.frame_resultado, text="Generar otro código", command=self.resetear, width=20).pack(pady=15)
        
        # Botón volver
        tk.Button(self.frame, text="← Volver", command=self.on_volver).pack(pady=20)
    
    def generar(self):
        monto = self.entrada_monto.get().strip()
        descripcion = self.entrada_descripcion.get().strip()
        
        try:
            monto_float = float(monto)
            if monto_float <= 0:
                raise ValueError()
        except:
            messagebox.showerror("Error", "Ingresa un monto válido")
            return
        
        codigo, mensaje = CodigoControlador.generar_codigo_pago(monto_float, descripcion)
        
        if codigo:
            self.label_codigo.config(text=codigo["cod_codigo"])
            self.label_monto_generado.config(text=f"Monto: {formatear_dinero(codigo['cod_monto'])}")
            self.label_expira.config(text="Expira en 5 minutos")
            
            self.frame_form.pack_forget()
            self.frame_resultado.pack(pady=10)
        else:
            messagebox.showerror("Error", mensaje)
    
    def resetear(self):
        self.entrada_monto.delete(0, tk.END)
        self.entrada_descripcion.delete(0, tk.END)
        self.frame_resultado.pack_forget()
        self.frame_form.pack(pady=10)
    
    def mostrar(self):
        self.resetear()
        self.frame.pack(expand=True)
    
    def ocultar(self):
        self.frame.pack_forget()