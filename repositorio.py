import mysql.connector
from database import get_connection
from modelo import Usuario, Cancion, Album, Artista, Preferencia
#Conectando a la base de datos
"""Comentado mientras se prueba el env
def get_connection():
    try:
        return mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "admin",
            database = "musica"
        )
    except Error as e:
        print("No se logra conectar")
        raise #Si no se logra conectar, el raise muestra el error exacto que existe"""
class Usuario_Repositorio:
    #FUNCIONES DE USUARIO CREATE, READ, UPDATE, DELETE
    def agregar_usuario(usuario: Usuario):
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "INSERT INTO USUARIO (NOMBRE, EDAD) VALUES (%s, %s)"
                cursor.execute(sql,(usuario.nombre, usuario.edad))
                conexion.commit() #Guardando
                filas = cursor.rowcount
                if not filas or filas == 0:
                    return ("No se realizaron cambios")
                return usuario #Devuelve el objeto con que se creo el nuevo usuario
    def eliminar_usuario(id:int):
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "DELETE FROM USUARIO WHERE ID = %s"
                cursor.execute(sql,(id,))
                conexion.commit()
                return cursor.rowcount #Devuelve cantidad de filas con cambios
    def buscar_cantidad_por_nombre(nombre:str):
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "SELECT COUNT(*) FROM USUARIO WHERE NOMBRE = %s"
                cursor.execute(sql, (nombre,))
                resultados = cursor.fetchone()
                return resultados["COUNT(*)"] #Devuelve cantidad de usuarios con nombre ingresado
    def buscar_por_id(id:int):
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "SELECT * FROM USUARIO WHERE ID = %s"
                cursor.execute(sql,(id,))
                resultado = cursor.fetchone()
                usuario = Usuario(resultado["NOMBRE"], resultado["EDAD"], id)
                return usuario #Devuelve objeto 
    def buscar_usuario_por_nombre(nombre:str):
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "SELECT *  FROM USUARIO WHERE NOMBRE= %s"
                cursor.execute(sql,(nombre,))
                resultado = cursor.fetchone()
                usuario = Usuario(resultado["NOMBRE"], resultado["EDAD"], resultado["ID"])
                return usuario #devuelve objeto
                
class Cancion_Repositorio:
    #funciones relacionadas a las canciones READ
    def buscar_todas():
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "SELECT * FROM CANCION"
                cursor.execute(sql)
                canciones = cursor.fetchall()
                songs = []
                for _ in canciones:
                    song = Cancion(_["NOMBRE"], _["ALBUM_ID"],_["ID"])
                    songs.append(song)
                return songs #Devuelve lista de  objetos
    def buscar_cancion_por_id(id:int):
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "SELECT * FROM CANCION WHERE ID = %s"
                cursor.execute(sql,(id,))
                cancion = cursor.fetchone()
                song = Cancion(cancion["NOMBRE"], cancion["ALBUM_ID"],id)
                return song #Devuelve objeto
    def buscar_cancion_por_nombre(nombre:str):
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "SELECT * FROM CANCION WHERE NOMBRE = %s" #ESTANDARIZAR NOMBRES
                cursor.execute(sql,(nombre,))
                canciones = cursor.fetchall() #Arroja solo resultados exactos, 
                #sin embargo previniendo canciones con nombre igual se deja que se guarde en lista
                songs = []
                for _ in canciones:
                    song = Cancion(_["NOMBRE"], _["ALBUM_ID"],_["ID"])
                    songs.append(song)
                return songs #Devuelve listado de objetos con canciones
    def buscar_canciones_por_album(album_id:int):
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "SELECT * FROM CANCION WHERE ALBUM_ID = %s"
                cursor.execute(sql, (album_id,))
                canciones = cursor.fetchall()
                if canciones is None or not canciones:
                    return f'No hay resultados de la búsqueda'
                songs = []
                for _ in canciones:
                    song = Cancion(_["NOMBRE"], _["ALBUM_ID"],_["ID"])
                    songs.append(song)
                return songs #devuelve lista de objetos
class Album_Repositorio:
    #funciones relacionadas al album READ
    def buscar_todos():
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM ALBUM")
                resultado = cursor.fetchall()
                albums = []
                for _ in resultado:
                    album = Album(_["NOMBRE"],_["ARTISTA_ID"],_["ID"])
                    albums.append(album)
                return albums 
    def buscar_album_por_id(id:int):
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "SELECT * FROM ALBUM WHERE ID = %s"
                cursor.execute(sql,(id,))
                album = cursor.fetchone()
                resultado = Album(album["NOMBRE"],album["ARTISTA_ID"],album["ID"])
                return resultado #devuelve objeto
    def buscar_album_por_artista_id(artista_id:int):
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "SELECT * FROM ALBUM WHERE ARTISTA_ID = %s"
                cursor.execute(sql,(artista_id,))
                albums = cursor.fetchall()
                resultado = []
                for _ in albums:
                    album = Album(_["NOMBRE"], _["ARTISTA_ID"],_["ID"])
                    resultado.append(album)
                return resultado #devuelve lista de objetos
    def buscar_album_por_nombre(nombre:str):
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "SELECT * FROM ALBUM WHERE NOMBRE = %s" #ESTANDARIZAR NOMBRES
                cursor.execute(sql,(nombre,))
                albums = cursor.fetchall()
                resultado = []
                for _ in albums:
                    album = Album(_["NOMBRE"], _["ARTISTA_ID"],_["ID"])
                    resultado.append(album)
                return resultado #devuelve lista de objetos
class Artista_Repositorio:
    def buscar_todos():
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM ARTISTA")
                resultado = cursor.fetchall()
                artistas = []
                for _ in resultado:
                    artista = Artista(_["NOMBRE"]),_["ID"]
                    artistas.append(artista)
                return artistas #devuelve lista de objetos
    def buscar_artista_por_id(id:int):
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "SELECT * FROM ARTISTA WHERE ID = %s"
                cursor.execute(sql, (id,))
                artista = cursor.fetchone()
                if artista is None or not artista:
                    return f'No se tienen resultados de la búsqueda'
                artist = Artista(artista["NOMBRE"],artista["ID"])
                return artist #devuelve lista de objetos
    def buscar_artista_por_nombre(nombre:str):
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "SELECT * FROM ARTISTA WHERE NOMBRE = %s"
                cursor.execute(sql,(nombre,))
                artista = cursor.fetchall()
                artists = []
                for _ in artista:
                    cantante = Artista(_["NOMBRE"],_["ID"])
                    artists.append(cantante)
                return artists #devuelve lista de objetos
class Preferencia_Repositorio:
    def agregar_preferencia(preferencia:Preferencia):
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "INSERT INTO PREFERENCIA (USUARIO_ID, CANCION_ID, NIVEL_GUSTO) VALUES (%s, %s, %s)"
                cursor.execute(sql,(preferencia.usuario_id, preferencia.cancion_id, preferencia.nivel_gusto))
                conexion.commit()
                filas = cursor.rowcount
                if not filas:
                    return f"No se realizaron cambios."
                return preferencia #devuelve el objeto que se agrego
    def ver_preferencias_por_usuario(usuario_id:int):
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "SELECT * FROM PREFERENCIA WHERE USUARIO_ID = %s"
                cursor.execute(sql, (usuario_id,))
                resultados = cursor.fetchall()
                return resultados #Entrega una lista de diccionarios con las preferencias
    def ver_preferencias_por_cancion(cancion_id:int):
        #Para consultas de likes en canciones
        with get_connection() as conexion:
            with conexion.cursor(dictionary=True) as cursor:
                sql = "SELECT COUNT(*) FROM PREFERENCIA WHERE CANCION_ID = %s"
                cursor.execute(sql,(cancion_id,))
                conteo = cursor.fetchone()
                return conteo["COUNT(*)"]#devuelve la cantidad de veces guardada la cancion

