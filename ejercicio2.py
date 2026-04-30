import os
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

palabra = "Expecto PatronumExpecto Patronu"
key = "12345678901234567890123456789012"

palabra_bytes = palabra.encode("utf-8")
key_bytes = key.encode("utf-8")


ivs_fijos = {
    "CBC": bytes.fromhex("00112233445566778899aabbccddeeff"),
    "CFB": bytes.fromhex("11223344556677889900aabbccddeeff"),
    "OFB": bytes.fromhex("0f1e2d3c4b5a69788796a5b4c3d2e1f0"),
}

def aplicar_padding(data):
    padder = padding.PKCS7(128).padder()
    return padder.update(data) + padder.finalize()


def quitar_padding(data):
    unpadder = padding.PKCS7(128).unpadder()
    return unpadder.update(data) + unpadder.finalize()

def cifrar_aes(modo, data, key, iv=None):

    if modo == "CBC" or modo == "CFB" or modo == "OFB":
        if iv is None:
            iv = os.urandom(16)

    if modo == "CBC":
        cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
        data = aplicar_padding(data)

    elif modo == "CFB":
        cipher = Cipher(algorithms.AES(key), modes.CFB(iv))

    elif modo == "OFB":
        cipher = Cipher(algorithms.AES(key), modes.OFB(iv))

    elif modo == "ECB":
        cipher = Cipher(algorithms.AES(key), modes.ECB())
        data = aplicar_padding(data)

    else:
        raise ValueError("Modo incorrecto") 

    encryptor = cipher.encryptor()
    cifrado = encryptor.update(data) + encryptor.finalize()

    return cifrado, iv

def descifrar_aes(modo, data, key, iv=None):
    if modo == "CBC" or modo == "CFB" or modo == "OFB":
        if iv is None:
            raise ValueError("IV es necesario para este modo")

    if modo == "CBC":
        cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
    
    elif modo == "CFB":
        cipher = Cipher(algorithms.AES(key), modes.CFB(iv))

    elif modo == "OFB":
        cipher = Cipher(algorithms.AES(key), modes.OFB(iv))

    elif modo == "ECB":
        cipher = Cipher(algorithms.AES(key), modes.ECB())
    
    else:
        raise ValueError("Modo incorrecto")
    
    decryptor = cipher.decryptor()
    descifrado = decryptor.update(data) + decryptor.finalize()

    if modo == "CBC" or modo == "ECB":
        descifrado = quitar_padding(descifrado)

    return descifrado


modos = ["CBC", "OFB", "CFB", "ECB"]

print("=== CIFRADO CON IV FIJO ===\n")

for modo in modos:
    iv = ivs_fijos.get(modo, None)
    ciphertext, iv_usado = cifrar_aes(modo, palabra_bytes, key_bytes, iv)
    plaintext_recuperado = descifrar_aes(modo, ciphertext, key_bytes, iv_usado)

    bloques = [ciphertext[i:i+16] for i in range(0, len(ciphertext), 16)]

    print(f"Modo: {modo}")
    print("IV utilizado:", iv_usado.hex() if iv_usado else "No usa IV")
    for j in range(len(bloques)):
        print(f"  Bloque {j+1}: {bloques[j].hex()}")
    print("Texto cifrado completo:", ciphertext.hex())
    print("Texto descifrado:", plaintext_recuperado.decode("utf-8"))
    print("-" * 60)