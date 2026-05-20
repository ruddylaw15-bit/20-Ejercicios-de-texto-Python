#Filtro de lenguaje inapropiado.
#Pedir una párrafo y sensurar las malas palabras con (***) 
#crear lista de palabras prohibidas.
prohibidos=("tonto", "mierda", "puto", "estupido", "fraile", "mamon", "perro")
parrafo=input("Ingrese un párrafo: ")
for palabra in prohibidos:
    asteriscos="*"* len(palabra)
    parrafo=parrafo.replace(palabra, asteriscos)
print(parrafo)     