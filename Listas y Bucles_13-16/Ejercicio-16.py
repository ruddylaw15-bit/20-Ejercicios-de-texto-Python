#Remplazo de Patrones Múltiples.
#Toma una cadena y un diccionario de sustituciones {"A":"1","E":"2",...}
#Modifica la cadena la cadena original para que todas las claves del diccionario
#sean remplazadas por sus valores
cadena_org="1474886"
#El diccionario puede ser con números o letras, solo se necesita cambiar eel orden
#"4":"A". 4444=AAAA o "A":"4".  AAAA=4444. El resultado sera segun la asignación.
diccionario={"4":"A","7":"B","1":"C","8":"L","6":"0"}
cadena_mdf=cadena_org
for clave, valor in diccionario.items():
    cadena_mdf=cadena_mdf.replace(clave, valor)
print(cadena_mdf)    