from multiprocessing import Pool, cpu_count
from cifrado import descifrar_mensaje

# ----------------------------
# CONFIGURACIÓN
# ----------------------------
ARCHIVO_DICCIONARIO = "diccionario.txt"
ARCHIVO_MENSAJES = "mensajes4002.txt"


# ----------------------------
# FUNCIONES
# ----------------------------

def cargar_diccionario():
    with open(ARCHIVO_DICCIONARIO, "r", encoding="utf-8") as f:
        return [line.strip() for line in f]


def cargar_mensajes():
    with open(ARCHIVO_MENSAJES, "rb") as f:
        return f.readlines()  # cada línea = mensaje cifrado


def es_valido(texto):
    """
    Heurística para saber si el descifrado es correcto
    (puedes mejorarla)
    """
    try:
        texto = texto.decode() if isinstance(texto, bytes) else texto
        return all(c.isprintable() for c in texto) and len(texto) > 5
    except:
        return False


def probar_password(args):
    password, mensaje = args

    try:
        resultado = descifrar_mensaje(mensaje.strip(), password)

        if es_valido(resultado):
            return password, resultado

    except Exception:
        pass

    return None


# ----------------------------
# MAIN
# ----------------------------

if __name__ == "__main__":
    passwords = cargar_diccionario()
    mensajes = cargar_mensajes()

    print(f"[+] Probando {len(passwords)} claves en {len(mensajes)} mensajes...")
    print(f"[+] Usando {cpu_count()} procesos\n")

    for i, mensaje in enumerate(mensajes):
        print(f"[+] Descifrando mensaje {i+1}...")

        # combinaciones password + mensaje
        tareas = [(p, mensaje) for p in passwords]

        with Pool(cpu_count()) as pool:
            for resultado in pool.imap_unordered(probar_password, tareas):
                if resultado:
                    password, texto = resultado
                    print("\n✅ ENCONTRADO!")
                    print("Password:", password)
                    print("Mensaje:", texto)
                    pool.terminate()
                    break