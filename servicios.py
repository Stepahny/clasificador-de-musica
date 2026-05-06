from repositorio import Usuario_Repositorio, Cancion_Repositorio, Album_Repositorio, Preferencia_Repositorio, Artista_Repositorio
from modelo import Usuario, Album, Artista, Cancion, Preferencia

"""SERVICIOS
USUARIO: Crear, editar o eliminar usuario. Agregar o eliminar preferencia musical.
CANCION, ALBUM, ARTISTA no se podran editar, solamente se podran agregar a preferencias
musicales pasivamente."""

class Usuario_Servicio:
    def buscar_usuario(nombre:str):
        filas = Usuario_Repositorio.buscar_cantidad_por_nombre(nombre)
        if filas == 0:
            raise ValueError('El usuario ingresado no existe')
        usuario = Usuario_Repositorio.buscar_usuario_por_nombre(nombre)
        return usuario #devuelve objeto
    def crear_usuario(nombre:str, edad:int):
        #Reglas de negocio: Evitar duplicados, evitar usuarios de < 12 años
        validacion_duplicados = Usuario_Repositorio.buscar_cantidad_por_nombre(nombre)
        if validacion_duplicados > 0:
            raise ValueError("El nombre ingresado ya existe, intente nuevamente")
        if len(nombre) > 20:
            raise ValueError('La longitud máxima es 20 caracteres, intente de nuevo.')
        if edad < 12:
            raise ValueError("La edad mínima es de 12 años, intente nuevamente")
        usuario = Usuario(nombre, edad)
        Usuario_Repositorio.agregar_usuario(usuario)
        return usuario #devuelve objeto creado
    def borrar_usuario(nombre: str):
        #validacion_duplicados = Usuario_Repositorio.buscar_cantidad_por_nombre(nombre)
        usuario = Usuario_Servicio.buscar_usuario(nombre)
        if usuario == 0:
            raise ValueError('El usuario ingresado no existe')
        filas = Usuario_Repositorio.eliminar_usuario(usuario.id)
        return filas
    def agregar_preferencia_musical(usuario_id:int, cancion_id:int, nivel_gusto:str):
        #No se valida para evitar duplicados ya que la bd no permite ingresar duplicados
        preferencia = Preferencia(usuario_id, cancion_id, nivel_gusto)
        Preferencia_Repositorio.agregar_preferencia(preferencia)
        return preferencia 
    def estadisticas_canciones(nombre:str):
        conteo = Preferencia_Repositorio.ver_preferencias_por_cancion(cancion_id) 
        return conteo 
    def ver_todas_las_preferencias(usuario:str):
        usuario_id = Usuario_Repositorio.obtener_id_por_nombre(usuario)
        likes = Preferencia_Repositorio.ver_preferencias_por_usuario(usuario_id)
        preferencias = []
        for _ in likes:
            preferencia = Preferencia(usuario_id, _["CANCION_ID"], _["NIVEL_GUSTO"])
            preferencias.append(preferencia)
        return preferencias #lista de objetos con preferencias
    def buscar_id(usuario:str):
        id = Usuario_Repositorio.obtener_id_por_nombre(usuario)
        return id

    #Ya que solamente se tiene los datos de usuario nombre y edad, solamente se dejan
    #activas las opciones de agregar o eliminar usuario.
class Cancion_Servicio:
    def buscar_por_id(id:int):
        cancion = Cancion_Repositorio.buscar_cancion_por_id(id)
        return cancion #devuelve objeto
    def buscar_por_nombre(nombre:str):
        if len(nombre) > 20:
            raise ValueError("Intente nuevamente con una cancion de menos de 20 caracteres")
        canciones = Cancion_Repositorio.buscar_cancion_por_nombre(nombre) #Recibe lista de objetos
        return canciones #devuelve lista de objetos
    def buscar_por_album_id(album_id:int):
        cancion = Cancion_Repositorio.buscar_canciones_por_album(album_id)
        return cancion
    def listar_todas():
        canciones = Cancion_Repositorio.buscar_todas() #Esto da como resultado una lista de objetos
        return canciones    
class Album_Servicio:
    def buscar_por_id(id:int):
        album = Album_Repositorio.buscar_album_por_id(id)
        return album
    def buscar_por_nombre(nombre:str):
        if len(nombre) > 20:
            raise ValueError("Intente nuevamente con una cancion de menos de 20 caracteres")
        album = Album_Repositorio.buscar_album_por_nombre(nombre)
        return album
    def buscar_por_artista_id(artista_id:int):
        album = Album_Repositorio.buscar_album_por_artista_id(artista_id)
        return album
    def listar_todos():
        albums = Album_Repositorio.buscar_todos()
        return albums

class Artista_Servicio:
    def buscar_todos():
        artistas = Artista_Repositorio.buscar_todos()
        return artistas
    def buscar_por_id(id:int):
        artista = Artista_Repositorio.buscar_artista_por_id(id)
        return artista
    def buscar_por_nombre(nombre:str):
        if len(nombre) > 20:
            raise ValueError("Intente nuevamente con una cancion de menos de 20 caracteres")
        artista =  Artista_Repositorio.buscar_artista_por_nombre(nombre)
        return artista

    



        
