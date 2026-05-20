#Comprobador inteligente.
palabra1=input("Ingrese una palabra: ")
palabra2=input("Ingrese una palabra: ")
if palabra1.lower()==palabra2.lower():
    print("Las palabras ingresadas son identicas ignorando mayusculas y minúsculas.")
else:
    print("Las palabras son diferentes.")
