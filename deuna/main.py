import tkinter as tk
from vista.login_vista import LoginVista
from vista.menu_vista import MenuVista
from vista.pago_vista import PagoVista
from vista.generar_codigo_vista import GenerarCodigoVista
from vista.historial_vista import HistorialVista
from controlador.auth_controlador import AuthControlador

class App:
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("DEUNA - Sistema de Pagos")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        self.crear_vistas()
        self.mostrar_login()
    
    def crear_vistas(self):
        self.login_vista = LoginVista(self.root, self.on_login_exitoso)
        self.menu_vista = MenuVista(self.root, self.mostrar_pago, self.mostrar_generar_codigo, self.mostrar_historial, self.on_logout)
        self.pago_vista = PagoVista(self.root, self.mostrar_menu)
        self.generar_codigo_vista = GenerarCodigoVista(self.root, self.mostrar_menu)
        self.historial_vista = HistorialVista(self.root, self.mostrar_menu)
    
    def ocultar_todas(self):
        self.login_vista.ocultar()
        self.menu_vista.ocultar()
        self.pago_vista.ocultar()
        self.generar_codigo_vista.ocultar()
        self.historial_vista.ocultar()
    
    def mostrar_login(self):
        self.ocultar_todas()
        self.login_vista.mostrar()
    
    def mostrar_menu(self):
        self.ocultar_todas()
        self.menu_vista.mostrar()
    
    def mostrar_pago(self):
        self.ocultar_todas()
        self.pago_vista.mostrar()
    
    def mostrar_generar_codigo(self):
        self.ocultar_todas()
        self.generar_codigo_vista.mostrar()
    
    def mostrar_historial(self):
        self.ocultar_todas()
        self.historial_vista.mostrar()
    
    def on_login_exitoso(self):
        self.mostrar_menu()
    
    def on_logout(self):
        AuthControlador.logout()
        self.mostrar_login()
    
    def iniciar(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = App()
    app.iniciar()