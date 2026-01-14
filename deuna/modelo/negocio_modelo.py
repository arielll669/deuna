from modelo.conexion import supabase

class NegocioModelo:
    
    @staticmethod
    def obtener_por_id(negocio_id):
        respuesta = supabase.table("negocios").select("*").eq("neg_id", negocio_id).execute()
        if respuesta.data:
            return respuesta.data[0]
        return None
    
    @staticmethod
    def obtener_por_usuario(usuario_id):
        respuesta = supabase.table("negocios").select("*").eq("neg_usuario_id", usuario_id).execute()
        if respuesta.data:
            return respuesta.data[0]
        return None
    
    @staticmethod
    def obtener_todos():
        respuesta = supabase.table("negocios").select("*").eq("neg_activo", True).execute()
        return respuesta.data