#Generador de Automatizado de Siglas.
#Simplificar organizaciones en siglas como:
#("Organización de las Naciones Unidas") y retorne limpiamente ("ONU")
name_org=input("Ingrese el nombre de la organizacion: ")
siglas=""
conectores_prohibidos=["de", "del", "la", "las", "el", "los", "y", "en"]
palabras=name_org.split()
for palabra in palabras:
    if palabra.lower() not in conectores_prohibidos:
        siglas+=palabra[0].upper()
print(f"las sisiglas correspondientes son {siglas}")        