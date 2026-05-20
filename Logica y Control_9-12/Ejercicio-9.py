#Reçubustez de Contraseña.
#Verificar que tenga 8 caracteres y no contenga "123" o "clave".
password=input("Ingrese su contraseña: ")
largo_contraseña=len(password)==8
invalido="clave" not in password.lower() and "123" not in password
if largo_contraseña and invalido:
    print("Contraseña robusta y valida")
else:
     print("""Cconraseña insegura, tinene más de 8 caractares y
no debe incluir 'clave' o '123'.""")