from typing import Optional
class Usuario:
    def __init__(self, nombre:str, edad:int,id:Optional[int] = None):
        #Validaciones antes de guardar los datos
        if not isinstance(nombre, str):
            raise ValueError("El nombre debe ser de tipo string")
        if not nombre or nombre.strip() =="":
            raise ValueError("El nombre no puede ser vacío")
        if not isinstance(edad, int):
            raise ValueError("La edad debe ser de tipo entero")
        #Si pasa de aqui la edad y nombre son validos
        self.nombre = nombre
        self.edad  =  edad
        self.id = id
class Cancion:
    def __init__(self, nombre:str, album_id:int,id:Optional[int] = None):
        if not isinstance (nombre, str):
            raise ValueError("El nombre debe ser string")
        if not nombre or nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacío")
        if not isinstance (album_id, int):
            raise ValueError("El album_id debe ser tipo entero")
        self.nombre = nombre
        self.album_id = album_id
class Album:
    def __init__(self, nombre:str, artista_id:int,id:Optional[int] = None):
        if not isinstance(nombre, str):
            raise ValueError("El nombre debe ser tipo string")
        if not nombre or nombre.strip() == "":
            raise ValueError("El nombre no puede ser vacío")
        if not isinstance(artista_id, int):
            raise ValueError("El id de artista debe ser tipo entero")
        self.nombre = nombre
        self.artista_id = artista_id
class Artista:
    def __init__(self, nombre:str,id:Optional[int] = None):
        if not isinstance(nombre, str,):
            raise ValueError("El nombre debe ser de tipo string")
        if not nombre or nombre.strip() == "":
            raise ValueError("El nombre no puede ser vacío")
        self.nombre = nombre
class Preferencia:
    def __init__(self, usuario_id:int, cancion_id:int, nivel_gusto:str):
        if not isinstance (usuario_id, int):
            raise ValueError("El usuario_id debe ser tipo entero")
        if not isinstance (cancion_id, int):
            raise ValueError("El cancion_id debe ser tipo entero")
        opciones = ["Alto", "Medio","Bajo"]
        if nivel_gusto not in opciones:
            raise ValueError("Las opciones son Alto, Medio, Bajo. Intente nuevamente.")
        self.usuario_id = usuario_id
        self.cancion_id = cancion_id
        self.nivel_gusto = nivel_gusto
