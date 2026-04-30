import hashlib

def calcular_sha256(texto):
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()

textos = [
    "Juro solemnemente que mis intenciones no son buenas",
    "Juro solemnemente que mis intenciones no son buenas.",
    "Juro solemnemente que mis intenciones no son Buenas",
    "juro solemnemente que mis intenciones no son buenas",
    "Juro solemnemente que mis intenciones no son malas",
]

print("=== HASHES SHA-256 DE LOS TEXTOS DEL EJERCICIO ===\n")

for i, texto in enumerate(textos, start=1):
    hash_resultado = calcular_sha256(texto)
    print(f"Texto {i}: {texto}")
    print(f"SHA-256: {hash_resultado}")
    print("-" * 80)


print("\n=== CÁLCULO DE SHA-256 INGRESANDO TEXTO POR TECLADO ===")
texto_usuario = input("Ingrese un texto: ")
print("SHA-256:", calcular_sha256(texto_usuario))