from modelo.conexion import supabase

class TransaccionModelo:
    
    @staticmethod
    def crear_transaccion(codigo_pago_id, usuario_origen_id, negocio_destino_id, monto, saldo_anterior, saldo_nuevo, descripcion=""):
        respuesta = supabase.table("transacciones").insert({
            "tra_codigo_pago_id": codigo_pago_id,
            "tra_usuario_origen_id": usuario_origen_id,
            "tra_negocio_destino_id": negocio_destino_id,
            "tra_monto": monto,
            "tra_tipo": "PAGO_CODIGO_UNICO",
            "tra_estado": "COMPLETADO",
            "tra_descripcion": descripcion,
            "tra_saldo_anterior_origen": saldo_anterior,
            "tra_saldo_nuevo_origen": saldo_nuevo
        }).execute()
        
        if respuesta.data:
            return respuesta.data[0]
        return None
    
    @staticmethod
    def obtener_por_usuario(usuario_id):
        respuesta = supabase.table("transacciones").select("*").eq("tra_usuario_origen_id", usuario_id).order("tra_fecha_hora", desc=True).execute()
        return respuesta.data
    
    @staticmethod
    def registrar_intento(codigo, usuario_id, resultado, mensaje):
        respuesta = supabase.table("intentos_pago").insert({
            "int_codigo": codigo,
            "int_usuario_id": usuario_id,
            "int_resultado": resultado,
            "int_mensaje": mensaje
        }).execute()
        return respuesta.data