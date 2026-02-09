class maquina_modelo :
    def __init__(self , codigo , nombre_maquina , modelo_maquina , estado_maquina):
        self.codigo = codigo
        self.nombre_maquina = nombre_maquina
        self.modelo_maquina= modelo_maquina
        self.estado_maquina= estado_maquina
        
    def set_nombre(self,nuevo_nombre_maquina):
        self.nombre_maquina = nuevo_nombre_maquina
            
    def get_nombre(self):
        return self.nombre_maquina  
        
    def set_apellido(self, nuevo_codigo):
        self.codigo = nuevo_codigo
    
    def get_apellido(self):
        return self.codigo
      
    def set_cedula(self,nueva_modelo_maquina):
        self.modelo_maquina = nueva_modelo_maquina
        
    def get_cedula(self):
        return self.modelo_maquina
     
    def set_celular(self,nuevo_estado_maquina):
        self.estado_maquina = nuevo_estado_maquina
    
  
    def ver_infor_maquina(self):
        info= "codigo mauina" + self.codigo+  " nombre maquina "  + self.nombre_maquina   
        info= info + "  modelo maquina " + self.modelo_maquina + " estado maquina " + self.estado_maquina 
        return info