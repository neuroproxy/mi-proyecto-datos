"""
# --- Simulación: no toques esta parte ---
gestor = {"bd-ventas": "clave-octubre"}       # lo que guarda el gestor de secretos
base_de_datos = {"clave": "clave-octubre"}     # lo que acepta la base ahora mismo

def leer_secreto(secreto):
    print(f"   (leo '{secreto}' del gestor)")
    return gestor[secreto]

def conectar(contrasena):
    if contrasena != base_de_datos["clave"]:
        raise PermissionError("autenticación fallida")
    return "conexión OK"

# --- El proceso: lee la contraseña UNA vez, al arrancar ---
estado = {"contrasena": leer_secreto("bd-ventas")}

def conectar_con_reintento():
    """Conecta con estado["contrasena"]. Ante un PermissionError, relee el
    secreto del gestor UNA vez, lo guarda en estado y reintenta UNA vez."""
    try:
        return conectar(estado["contrasena"])
    except PermissionError:
        estado["contrasena"] = leer_secreto("bd-ventas")
        return conectar(estado["contrasena"])

# --- La noche: no toques ---
for hora in ["01:00", "02:00", "03:00", "04:00", "05:00"]:
    if hora == "03:00":
        print("-- 02:30: el gestor rota la contraseña --")
        gestor["bd-ventas"] = "clave-noviembre"
        base_de_datos["clave"] = "clave-noviembre"
    if hora == "05:00":
        print("-- 04:30: alguien cambia la clave en la base y no la guarda en el gestor --")
        base_de_datos["clave"] = "clave-a-mano"
    try:
        print(f"{hora} -> {conectar_con_reintento()}")
    except PermissionError as error:
        print(f"{hora} -> FALLA: {error}")

"""


def extraer_datos():
    datos = [
        {"producto": "Laptop", "precio": 999, "cantidad": 5},
        {"producto": "Mouse", "precio": 29, "cantidad": 50},
        {"producto": "Teclado", "precio": 79, "cantidad": 30},
    ]
    return datos

def calcular_iva(precio, tasa=0.21):
    return precio*tasa

def calcular_datos(datos):
    total = sum(item["precio"] * item["cantidad"] for item in datos)
    if con_iva:
        total += calcular_iva(total)
    return total

if __name__ == "__main__":
    datos = extraer_datos()
    total = calcular_datos(datos)
    print(f"Total de ventas (con IVA): {total:,.2f} $")
    print(f"Probado")

