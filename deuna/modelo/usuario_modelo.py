from modelo.conexion import supabase

class UsuarioModelo:
    
    @staticmethod
    def obtener_por_cedula(cedula):
        respuesta = supabase.table("usuarios").select("*").eq("usu_cedula", cedula).execute()
        if respuesta.data:
            return respuesta.data[0]
        return None
    
    @staticmethod
    def obtener_por_id(usuario_id):
        respuesta = supabase.table("usuarios").select("*").eq("usu_id", usuario_id).execute()
        if respuesta.data:
            return respuesta.data[0]
        return None
    
    @staticmethod
    def actualizar_saldo(usuario_id, nuevo_saldo):
        respuesta = supabase.table("usuarios").update({
            "usu_saldo": nuevo_saldo
        }).eq("usu_id", usuario_id).execute()
        return respuesta.data
    
    @staticmethod
    def actualizar_ultimo_acceso(usuario_id):
        from datetime import datetime
        respuesta = supabase.table("usuarios").update({
            "usu_ultimo_acceso": datetime.now().isoformat()
        }).eq("usu_id", usuario_id).execute()
        return respuesta.data