import tkinter as tk
from tkinter import messagebox
from controlador.codigo_controlador import CodigoControlador
from controlador.pago_controlador import PagoControlador
from utils.helpers import formatear_dinero

class PagoVista:
    
    def __init__(self, root, on_volver):
        self.root = root
        self.on_volver = on_volver
        self.frame = tk.Frame(root)
        self.info_codigo = None
        self.crear_widgets()
    
    def crear_widgets(self):
        # Título
        tk.Label(self.frame, text="Pagar con código", font=("Arial", 18, "bold")).pack(pady=20)
        
        # Frame para ingresar código
        self.frame_codigo = tk.Frame(self.frame)
        self.frame_codigo.pack(pady=10)
        
        tk.Label(self.frame_codigo, text="Ingresa el código de 6 dígitos:").pack(pady=5)
        self.entrada_codigo = tk.Entry(self.frame_codigo, width=20, font=("Arial", 16), justify="center")
        self.entrada_codigo.pack(pady=10)
        tk.Button(self.frame_codigo, text="Validar código", command=self.validar_codigo, width=20).pack(pady=10)
        
        # Frame para confirmar pago
        self.frame_confirmar = tk.Frame(self.frame)
        
        self.label_negocio = tk.Label(self.frame_confirmar, text="", font=("Arial", 12))
        self.label_negocio.pack(pady=5)
        
        self.label_monto = tk.Label(self.frame_confirmar, text="", font=("Arial", 20, "bold"))
        self.label_monto.pack(pady=10)
        
        tk.Label(self.frame_confirmar, text="Ingresa tu PIN:").pack(pady=5)
        self.entrada_pin = tk.Entry(self.frame_confirmar, width=10, font=("Arial", 16), show="*", justify="center")
        self.entrada_pin.pack(pady=5)
        
        tk.Button(self.frame_confirmar, text="Confirmar pago", command=self.confirmar_pago, width=20, height=2).pack(pady=15)
        tk.Button(self.frame_confirmar, text="Cancelar", command=self.cancelar).pack(pady=5)
        
        # Botón volver
        tk.Button(self.frame, text="← Volver", command=self.on_volver).pack(pady=20)
    
    def validar_codigo(self):
        codigo = self.entrada_codigo.get().strip()
        
        if len(codigo) != 6 or not codigo.isdigit():
            messagebox.showerror("Error", "El código debe ser de 6 dígitos")
            return
        
        resultado, mensaje = CodigoControlador.validar_codigo(codigo)
        
        if resultado:
            self.info_codigo = resultado
            negocio = resultado["negocio"]
            monto = resultado["codigo_pago"]["cod_monto"]
            
            self.label_negocio.config(text=f"Pagar a: {negocio['neg_nombre_comercial']}")
            self.label_monto.config(text=formatear_dinero(monto))
            
            self.frame_codigo.pack_forget()
            self.frame_confirmar.pack(pady=10)
        else:
            messagebox.showerror("Error", mensaje)
    
    def confirmar_pago(self):
        pin = self.entrada_pin.get().strip()
        codigo = self.entrada_codigo.get().strip()
        
        if not pin:
            messagebox.showerror("Error", "Ingresa tu PIN")
            return
        
        exito, mensaje = PagoControlador.realizar_pago(codigo, pin)
        
        if exito:
            messagebox.showinfo("Éxito", mensaje)
            self.resetear()
            self.on_volver()
        else:
            messagebox.showerror("Error", mensaje)
    
    def cancelar(self):
        self.resetear()
    
    def resetear(self):
        self.entrada_codigo.delete(0, tk.END)
        self.entrada_pin.delete(0, tk.END)
        self.info_codigo = None
        self.frame_confirmar.pack_forget()
        self.frame_codigo.pack(pady=10)
    
    def mostrar(self):
        self.resetear()
        self.frame.pack(expand=True)
    
    def ocultar(self):
        self.frame.pack_forget()