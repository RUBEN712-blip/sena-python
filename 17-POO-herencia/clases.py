#Herencia: es la posibilidad de compartir atributos y metodos 
#entre clases. y que diferentes clases hereden de otras

class Persona:
    def getNombre(self):
        return self.nombre

    def getApellidos(self):
        return self.apellidos
    
    
    def getApellidos(self):
            return self.altura


    def getApellidos(self):
            return self.edad
    

    def setNombre(self, nombre):
        self.nombre = nombre

    def setApellidos(self, apellidos):
        self.apellidos = apellidos

    def setAltura(self, altura):
            self.altura = altura


    def setEdad(self, edad):
            self.Edad = edad        



    def hablar(self):
        return "Estoy hablando"

    def caminar(self):
        return "Estoy caminando"

    def dormir(self):
            return "Estoy durmiendo"



class Informatico(Persona):
    def __init__(self):
        self.lenguajes = "HTML, CSS, JavaScript, PHP"
        self.experiencia = 5

    def getLenguajes(self):
        return self.lenguajes

    def aprender(self, Lenguajes):
         self.lenguajes = Lenguajes 
         return self.lenguajes

    def programar(self):
        return "Estoy programando"

    def repararPc(self):
         return "He reparado tu pc" 


class TecnicoRedes(Informatico):
    def __init__(self):
        super().__init__()
        self.auditarRedes = 'experto'
        self.experienciaRedes = 15

    def auditoria(self):
        return "Estoy auditando una red"
