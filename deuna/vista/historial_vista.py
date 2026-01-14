import tkinter as tk
from controlador.auth_controlador import AuthControlador
from modelo.transaccion_modelo import TransaccionModelo
from modelo.negocio_modelo import NegocioModelo
from utils.helpers import formatear_dinero

class HistorialVista:
    
    def __init__(self, root, on_volver):
        self.root = root
        self.on_volver = on_volver
        self.frame = tk.Frame(root)
        self.crear_widgets()
    
    def crear_widgets(self):
        # Título
        tk.Label(self.frame, text="Historial de transacciones", font=("Arial", 18, "bold")).pack(pady=20)
        
        # Frame para lista
        frame_lista = tk.Frame(self.frame)
        frame_lista.pack(pady=10, fill="both", expand=True)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(frame_lista)
        scrollbar.pack(side="right", fill="y")
        
        self.lista = tk.Listbox(frame_lista, width=50, height=15, font=("Arial", 10), yscrollcommand=scrollbar.set)
        self.lista.pack(side="left", fill="both", expand=True)
        
        scrollbar.config(command=self.lista.yview)
        
        # Botón volver
        tk.Button(self.frame, text="← Volver", command=self.on_volver).pack(pady=20)
    
    def cargar_historial(self):
        self.lista.delete(0, tk.END)
        
        usuario = AuthControlador.obtener_usuario_actual()
        if not usuario:
            return
        
        transacciones = TransaccionModelo.obtener_por_usuario(usuario["usu_id"])
        
        if not transacciones:
            self.lista.insert(tk.END, "No hay transacciones")
            return
        
        for t in transacciones:
            negocio = NegocioModelo.obtener_por_id(t["tra_negocio_destino_id"])
            nombre_negocio = negocio["neg_nombre_comercial"] if negocio else "Desconocido"
            fecha = t["tra_fecha_hora"][:16].replace("T", " ")
            monto = formatear_dinero(t["tra_monto"])
            
            linea = f"{fecha} | {nombre_negocio} | -{monto}"
            self.lista.insert(tk.END, linea)
    
    def mostrar(self):
        self.cargar_historial()
        self.frame.pack(expand=True)
    
    def ocultar(self):
        self.frame.pack_forget()