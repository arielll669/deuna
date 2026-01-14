from modelo.conexion import supabase
from datetime import datetime, timedelta
from config import CODIGO_EXPIRACION_MINUTOS
import random

class CodigoModelo:
    
    @staticmethod
    def generar_codigo():
        return str(random.randint(100000, 999999))
    
    @staticmethod
    def crear_codigo(negocio_id, monto, descripcion=""):
        codigo = CodigoModelo.generar_codigo()
        expiracion = datetime.now() + timedelta(minutes=CODIGO_EXPIRACION_MINUTOS)
        
        respuesta = supabase.table("codigos_pago").insert({
            "cod_codigo": codigo,
            "cod_negocio_id": negocio_id,
            "cod_monto": monto,
            "cod_descripcion": descripcion,
            "cod_estado": "ACTIVO",
            "cod_fecha_expiracion": expiracion.isoformat()
        }).execute()
        
        if respuesta.data:
            return respuesta.data[0]
        return None
    
    @staticmethod
    def obtener_por_codigo(codigo):
        respuesta = supabase.table("codigos_pago").select("*").eq("cod_codigo", codigo).eq("cod_estado", "ACTIVO").execute()
        if respuesta.data:
            return respuesta.data[0]
        return None
    
    @staticmethod
    def marcar_como_usado(codigo_id, usuario_pagador_id):
        respuesta = supabase.table("codigos_pago").update({
            "cod_estado": "USADO",
            "cod_usuario_pagador_id": usuario_pagador_id,
            "cod_fecha_pago": datetime.now().isoformat()
        }).eq("cod_id", codigo_id).execute()
        return respuesta.data