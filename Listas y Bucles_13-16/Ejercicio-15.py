#Cifrado César Simplificado.
#Remplazar palabra del usuario y devuelva un nuevo texo por el 
#caracter siguiente en el código unicode (dezplasamiento simple +1).
palabra_user=input("Ingrese una palabra: ")
palabra=""
for letra in palabra_user:
  remplazar=chr(ord(letra)+1)
  palabra += remplazar
print("Se remplazo la palabra ingresada por:",palabra)