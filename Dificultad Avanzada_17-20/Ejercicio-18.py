#Plantilla de Dinámica Inteligente.
#Escribe un formato que tome un texto base con marcadores como "{usuario}"
#e inyecte dinámica datos de un diccionario sin usar el método format clasico.
datos={
   "empresa": "Tech",
   "puesto": "Desarrolador de Python"
    }
datos["name"]=input("Ingrese su nombre: ")
txt_base="Hola {usuario}, sea bienvenido a {empresa}, tiene el puesto de {puesto}"

txt_base=txt_base.replace("{usuario}", datos["name"])
txt_base=txt_base.replace("{empresa}", datos["empresa"])
txt_base=txt_base.replace("{puesto}",datos["puesto"])
print(txt_base)