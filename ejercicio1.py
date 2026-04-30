palabra = "Expecto Patronum"
key = "12345678901234567890123456789012"

palabra_bytes = palabra.encode("utf-8")
key_bytes = key.encode("utf-8")

print(len(palabra_bytes))
print(len(key_bytes))

import os
iv = os.urandom(16)

print(iv)

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

cipher = Cipher(algorithms.AES(key_bytes), modes.CBC(iv))
encryptor = cipher.encryptor()
cifrado = encryptor.update(palabra_bytes) + encryptor.finalize()


print("Texto cifrado en bytes:", cifrado)
print("Texto cifrado en hexadecimal:", cifrado.hex())

decryptor = cipher.decryptor()
decrypted_palabra = decryptor.update(cifrado) + decryptor.finalize()

print("Texto descifrado en bytes:", decrypted_palabra)
print("Texto descifrado:", decrypted_palabra.decode("utf-8"))