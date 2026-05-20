#Interprete Elemental de Comandos.
#Diseña un bucle interactivo que lea cadenas de texto. Si el texto
#empieza con "LOG", imprime el contenido restante; si empieza con 
#"EXIT", termina la ejecución inmediatamente.
print("--- Intérprete de Comandos Iniciando ---")
while True:
    entrada=input("> ")
    if entrada=="EXIT":
        print("Cerrando Programa.")
        break
    elif entrada.startswith("LOG:"):
        mensaje=entrada.replace("LOG:", "")
        print("[REGISTRO]:",mensaje)
    else:
        print("Comando no reconocido.")
            