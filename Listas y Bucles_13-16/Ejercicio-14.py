#Limmpiador de Arreglos.
#Limpiar la lista: [" ana ", " luis", "pedro "], devolver limpia 
#y sin espacios reciduales
lista_sucia=[" ana ", " luis", "pedro "]
lista_limpia=[]
for name in lista_sucia:
    lista_limpia.append(name.strip())
print(lista_limpia)

