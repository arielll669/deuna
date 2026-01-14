from modelo.usuario_modelo import UsuarioModelo
from modelo.negocio_modelo import NegocioModelo
from modelo.codigo_modelo import CodigoModelo
from modelo.transaccion_modelo import TransaccionModelo
from controlador.auth_controlador import AuthControlador
from controlador.codigo_controlador import CodigoControlador

class PagoControlador:
    
    @staticmethod
    def realizar_pago(codigo, pin):
        usuario = AuthControlador.obtener_usuario_actual()
        if not usuario:
            TransaccionModelo.registrar_intento(codigo, None, "FALLIDO", "Usuario no autenticado")
            return False, "Usuario no autenticado"
        
        # Verificar PIN
        if not AuthControlador.verificar_pin(pin):
            TransaccionModelo.registrar_intento(codigo, usuario["usu_id"], "FALLIDO", "PIN incorrecto")
            return False, "PIN incorrecto"
        
        # Validar código
        resultado, mensaje = CodigoControlador.validar_codigo(codigo)
        if not resultado:
            TransaccionModelo.registrar_intento(codigo, usuario["usu_id"], "CODIGO_INVALIDO", mensaje)
            return False, mensaje
        
        codigo_pago = resultado["codigo_pago"]
        negocio = resultado["negocio"]
        monto = float(codigo_pago["cod_monto"])
        
        # Verificar saldo
        saldo_actual = float(usuario["usu_saldo"])
        if saldo_actual < monto:
            TransaccionModelo.registrar_intento(codigo, usuario["usu_id"], "SALDO_INSUFICIENTE", "Saldo insuficiente")
            return False, "Saldo insuficiente"
        
        # Realizar transferencia
        nuevo_saldo_usuario = saldo_actual - monto
        UsuarioModelo.actualizar_saldo(usuario["usu_id"], nuevo_saldo_usuario)
        
        # Sumar al dueño del negocio
        dueno = UsuarioModelo.obtener_por_id(negocio["neg_usuario_id"])
        nuevo_saldo_dueno = float(dueno["usu_saldo"]) + monto
        UsuarioModelo.actualizar_saldo(dueno["usu_id"], nuevo_saldo_dueno)
        
        # Marcar código como usado
        CodigoModelo.marcar_como_usado(codigo_pago["cod_id"], usuario["usu_id"])
        
        # Registrar transacción
        TransaccionModelo.crear_transaccion(
            codigo_pago["cod_id"],
            usuario["usu_id"],
            negocio["neg_id"],
            monto,
            saldo_actual,
            nuevo_saldo_usuario,
            codigo_pago["cod_descripcion"]
        )
        
        TransaccionModelo.registrar_intento(codigo, usuario["usu_id"], "EXITOSO", "Pago completado")
        
        # Actualizar usuario actual
        AuthControlador.usuario_actual["usu_saldo"] = nuevo_saldo_usuario
        
        return True, f"Pago de ${monto:.2f} a {negocio['neg_nombre_comercial']} exitoso"