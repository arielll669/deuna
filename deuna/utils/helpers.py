import bcrypt

def hashear_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def hashear_pin(pin):
    return bcrypt.hashpw(pin.encode(), bcrypt.gensalt()).decode()

def formatear_dinero(cantidad):
    return f"${float(cantidad):,.2f}"

def validar_cedula(cedula):
    if len(cedula) != 10:
        return False
    if not cedula.isdigit():
        return False
    return True

def validar_monto(monto):
    try:
        valor = float(monto)
        return valor > 0
    except:
        return False