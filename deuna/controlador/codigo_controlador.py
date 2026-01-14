from modelo.codigo_modelo import CodigoModelo
from modelo.negocio_modelo import NegocioModelo
from controlador.auth_controlador import AuthControlador
from datetime import datetime

class CodigoControlador:
    
    @staticmethod
    def generar_codigo_pago(monto, descripcion=""):
        usuario = AuthControlador.obtener_usuario_actual()
        if not usuario:
            return None, "Usuario no autenticado"
        
        negocio = NegocioModelo.obtener_por_usuario(usuario["usu_id"])
        if not negocio:
            return None, "No tienes un negocio asociado"
        
        if monto <= 0:
            return None, "El monto debe ser mayor a 0"
        
        codigo = CodigoModelo.crear_codigo(negocio["neg_id"], monto, descripcion)
        
        if codigo:
            return codigo, "Código generado exitosamente"
        return None, "Error al generar código"
    
    @staticmethod
    def validar_codigo(codigo):
        codigo_pago = CodigoModelo.obtener_por_codigo(codigo)
        
        if not codigo_pago:
            return None, "Código no válido o expirado"
        
        expiracion = datetime.fromisoformat(codigo_pago["cod_fecha_expiracion"].replace("Z", ""))
        if datetime.now() > expiracion:
            return None, "Código expirado"
        
        negocio = NegocioModelo.obtener_por_id(codigo_pago["cod_negocio_id"])
        
        return {
            "codigo_pago": codigo_pago,
            "negocio": negocio
        }, "Código válido"