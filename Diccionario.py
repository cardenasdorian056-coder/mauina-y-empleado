class datos_diccionario:
    def __init__(self):
        self.datos_diccionario = {
        "perro": "guau",
        "gato": "miau",
        "vaca": "muu"}
    
    
    def limpiar_diccionario(self):
        limpiar = self.datos_diccionario.clear()
        return limpiar
    def copiar_diccionario(self):
        copiar=self.datos_diccionario.copy()
        return
    def mostrar_items(self):
        items= self.datos_diccionario.items()
        return items
    def devolver_llave(self):
        llave= self.datos_diccionario.keys()
        return llave
    def sacar_valores(self):
        dar_valor= self.datos_diccionario.values
        return dar_valor
    def eleminar_elemento(self):
        eleminar = self.datos_diccionario.popitem()
        return eleminar
    def actualizar_diccionario(self , nuevo_diccionario):
        actualizar = self.datos_diccionario.update(nuevo_diccionario)
        return actualizar
    def imprimir_datos(self):
        for clave in self.datos_diccionario.keys():
            print(f"dato info  {self.datos_diccionario[clave]}")
    