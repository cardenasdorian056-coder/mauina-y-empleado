from Diccionario import datos_diccionario
from Empleado_modelo import Empleado_modelo 
from Api_BD_empleados import Api_BD
from Api_BD_maquinas import Api_BD_maquinas
from maquina_modelo import maquina_modelo
# codigo principal 
obj_Api = Api_BD()
obj_Api_maquina = Api_BD_maquinas()

obj_maquina=  [ "123 " , "pico de mineria" , "klzx"  , "ministro"]
obj_Empleado = Empleado_modelo("Dorian","cardenas","1090396992","350-3568391")
obj_Empleado2 = Empleado_modelo("Maria","perez","888909008","320-75834632")
obj_Empleado3 = Empleado_modelo ("pablo","maduro","1083729200","300-757493779")
obj_Empleado4 = Empleado_modelo("ana","zosa","888909008","320-75834632")

nueva_lista = [
            ["COD xxx ", "MONOBRAZO2 ", "JK1xxxx0" , "MINISTRO"], 
            ["cod345 "," camioneta", "kl2" , "en posesion"]
            
]
nuevo_elemento=[
    "cod 122 ", "metro" , "zk3" , "muerto"
]
insertar_elemento=(" xkx", "karretilla" , "zkl " , "dañao")


eliminar_posicion = (2)
buscar_texto = "sierra"


obj_Api_maquina.eliminar_posicion(eliminar_posicion)

obj_Api_maquina.insert_elemento(insertar_elemento)
obj_Api_maquina.agregar_elemento(nuevo_elemento)
obj_Api_maquina.agregar_nueva_lista(nueva_lista)
obj_Api_maquina.agregar_elemento(obj_maquina)
obj_Api_maquina.imprimir_info()
print(obj_Api_maquina.buscar_info())

obj_Api.guardar_empleado(obj_Empleado)
obj_Api.guardar_empleado(obj_Empleado2)
obj_Api.guardar_empleado(obj_Empleado3)
obj_Api.guardar_empleado(obj_Empleado4)

obj_Api.imprimir_Api()
obj_Api = Api_BD()
obj_Api_maquina = Api_BD_maquinas()

obj_diccionario= datos_diccionario()
info=obj_diccionario.sacar_valores()
print(info)
mostrar = obj_diccionario.mostrar_items()
print(mostrar)
nuevo_diccionario ={"leon": "rugido",
    "elefante": "barrito",
    "lobo": "aullido",
    "pajaro": "canto",
    "serpiente": "silbido"}
nuevo = obj_diccionario.actualizar_diccionario(nuevo_diccionario)
obj_diccionario.imprimir_datos()
