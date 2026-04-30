import hashlib

HASH_ESPERADO = "944a1e869969dd8a4b64ca5e6ebc209a"

def calcular_md5(ruta_archivo):
    md5 = hashlib.md5()

    with open(ruta_archivo, "rb") as archivo:
        for bloque in iter(lambda: archivo.read(4096), b""):
            md5.update(bloque)

    return md5.hexdigest()

archivo1 = r"ejercicio3\potion_felix1.txt"
archivo2 = r"ejercicio3\potion_felix2.txt"

hash1 = calcular_md5(archivo1)
hash2 = calcular_md5(archivo2)

print("Archivo:", archivo1)
print("MD5:", hash1)
print()

print("Archivo:", archivo2)
print("MD5:", hash2)
print()

print("Hash esperado del archivo original:", HASH_ESPERADO)
print()

if hash1 == HASH_ESPERADO:
    print(f"{archivo1} coincide con el archivo original.")
else:
    print(f"{archivo1} NO coincide con el archivo original.")

if hash2 == HASH_ESPERADO:
    print(f"{archivo2} coincide con el archivo original.")
else:
    print(f"{archivo2} NO coincide con el archivo original.")