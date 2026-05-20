#Analizador de Dominio.
#Extrar unicamente el dominio de un correo electronico ej:
#"juan@empresa.com" debe obtener "empresa.com" es el dominio.
correo=input("Ingrese su correo electronico de preferencia: ")
dominio=correo.split('@')[1]
print ("El dominio del correo ingresado es:",dominio)