# herencia : es la posibilidad de compartir atributos y metodos 
# entre clases . y que diferentes clases hereden de otras.
class Persona:
    """
    nombre 
    apellidos
    edad
    altura
    """

    def getNombre(self):
        return self.nombre

    def getApellidos(self):
        return self.apellidos
    
    def getAltura(self):
        return self.altura

    def getEdad(self):
        return self.edad

    def setNombre(self, nombre):
        self.nombre = nombre

    def setApellidos(self, apellidos):
        self.apellidos = apellidos 

    def setAltura(self, altura):
            self.altura = altura

    def setEdad(self, edad):
            self.edad = edad

    def hablar(self):
         return "Estoy hablando"

    def caminar(self):
         return "Estoy caminando"

    def dormir(self):
         return "Estoy durmiendo"

class Informatico(Persona):
     """
     lenguajes
     fix
     """

     def __init__(self):
          self.lenguajes = "HTML,  CSS, Java, JavaScript, PHP"
          self.experiencia = 5

     def getLenguajes(self):
               return self.lenguajes 

     def aprender(self, lenguajes):
               self.lenguajes = lenguajes
               return self.lenguajes

     def programar(self):
               return "Estoy programando"

     def repararPC(self):
               return "He reparado la PC"


class TecnicoRedes(Informatico):
    def __init__(self):
      super().__init__()    # llama datos de la clse pdre 
      self.auditarRedes = "experto"
      self.expericiaRedes = 15

    def auditoria(self):
          return "Fabricando una red"
             
      
           
          
               
    