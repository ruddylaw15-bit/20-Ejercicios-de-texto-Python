#Verificador Polidromos.
#Verificar si una palabra se le igual a la izquierda y derecha,
#eso es un polidromo ignorando los espacios.
palabra=input("Ingresa una palabra para verificar si es un polidromo: ")
texto=palabra.replace(" ","").lower()
if texto==texto[::-1]:
    print("La palabra es un polidromo:",texto)
else:
    print("La palabra no es un polidromo:",palabra[::-1])

    