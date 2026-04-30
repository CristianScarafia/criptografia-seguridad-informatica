def cifrado_cesar(texto, desplazamiento, modo="cifrar"):
    alfabeto = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    resultado = ""
    texto = texto.upper()
    desplazamiento = desplazamiento % 26

    if modo == "descifrar":
        desplazamiento = -desplazamiento

    for caracter in texto:
        if caracter in alfabeto:
            indice_original = alfabeto.index(caracter)
            nuevo_indice = (indice_original + desplazamiento) % 26
            resultado += alfabeto[nuevo_indice]
        else:
            resultado += caracter

    return resultado


def fuerza_bruta_cesar(texto):
    print("\n=== FUERZA BRUTA SOBRE EL TEXTO CIFRADO ===")
    for desplazamiento in range(1, 26):
        posible_texto = cifrado_cesar(texto, desplazamiento, modo="descifrar")
        print(f"Desplazamiento {desplazamiento}: {posible_texto}")


fuerza_bruta_cesar("VOGVCCZRIDLJ")