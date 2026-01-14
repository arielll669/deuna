from modelo.usuario_modelo import UsuarioModelo
import bcrypt

class AuthControlador:
    
    usuario_actual = None
    
    @staticmethod
    def login(cedula, password):
        usuario = UsuarioModelo.obtener_por_cedula(cedula)
        
        if not usuario:
            return False, "Usuario no encontrado"
        
        if not usuario["usu_activo"]:
            return False, "Usuario inactivo"
        
        # Verificar contraseña
        if not bcrypt.checkpw(password.encode(), usuario["usu_password_hash"].encode()):
            return False, "Contraseña incorrecta"
        
        UsuarioModelo.actualizar_ultimo_acceso(usuario["usu_id"])
        AuthControlador.usuario_actual = usuario
        
        return True, "Login exitoso"
    
    @staticmethod
    def verificar_pin(pin):
        if not AuthControlador.usuario_actual:
            return False
        
        return bcrypt.checkpw(pin.encode(), AuthControlador.usuario_actual["usu_pin_hash"].encode())
    
    @staticmethod
    def logout():
        AuthControlador.usuario_actual = None
    
    @staticmethod
    def obtener_usuario_actual():
        return AuthControlador.usuario_actual