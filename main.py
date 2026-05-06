from servicios import Album_Servicio, Artista_Servicio, Cancion_Servicio, Usuario_Servicio
def menu_principal():
    print('MENU PRINCIPAL:\n' \
    '1. Crear usuario\n' \
    '2. Eliminar usuario\n' \
    '3. Ingresar a mi usuario\n' \
    '4. Salir')

    opcion =int(input('Elige una opción: '))
    return opcion
def menu_usuario():
    print('MENU \n' \
    '1. Ver informacion de usuario\n' \
    '2. Ver todas las canciones\n' \
    '3. Ver todos los album\n' \
    '4. Ver todos los artistas\n' \
    '5. Ver mis preferencias guardadas\n' \
    '6. Agregar una preferencia nueva\n' \
    '7. Salir al menu principal')
    opcion = int(input('Elige una opción: '))
    return opcion
while True:
    opcion_1 = menu_principal()
    if opcion_1 == 1:
        nombre = input('Ingrese el nombre de usuario: ')
        edad = int(input('Ingrese la edad: '))
        usuario_creado = Usuario_Servicio.crear_usuario(nombre, edad)
        print(f'Se creo el usuario {usuario_creado.nombre} de edad {usuario_creado.edad}')
    elif opcion_1 == 2:
        usuario = input('Ingrese el usuario a eliminar: ')
        cambios = Usuario_Servicio.borrar_usuario(usuario)
        if cambios == 0:
            print(f'No se realizaron cambios')
        else:
            print(f'Se eliminó el usuario {usuario}')
    elif opcion_1 == 3:
        nombre = input('Ingrese el nombre de usuario: ')
        usuario = Usuario_Servicio.buscar_usuario(nombre)
        print(f'Se ingreso al usuario {usuario.nombre}')
        while True:
            opcion_2 = menu_usuario()
            if opcion_2 == 1:
                print(f'La informacion de usuario es Nombre: {usuario.nombre}, edad: {usuario.edad}')
            elif opcion_2 == 2:
                canciones = Cancion_Servicio.listar_todas()
                print('La lista de canciones es: ')
                for _ in canciones:
                    nombre_cancion,album_id = _.album_id, _.nombre                   
                    album_todo = Album_Servicio.buscar_por_id(album_id)
                    nombre_album,artista_id = album_todo.nombre,album_todo.artista_id
                    artista = Artista_Servicio.buscar_por_id(artista_id)
                    nombre_artista = artista.nombre
                    print(f'Cancion: {nombre_cancion}, Album: {nombre_album}, Artista: {nombre_artista}.')
            elif opcion_2 == 3:
                albums = Album_Servicio.listar_todos()
                print('La lista de albums es:')
                for _ in albums:
                    nombre_album,artista_id = _.nombre,_.artista_id
                    artista = Artista_Servicio.buscar_por_id(artista_id)
                    nombre_artista = artista.nombre
                    print(f'Album: {nombre_album}, Artista: {nombre_artista}')
            elif opcion_2 == 4:
                artistas = Artista_Servicio.buscar_todos()
                print('La lista de canciones es: ')
                for _ in artistas:
                    nombre_artista= _.nombre
                    print(f'Artista: {nombre_artista}')
            elif opcion_2 == 5:
                preferencias = Usuario_Servicio.ver_todas_las_preferencias(nombre)
                print(f'Las preferencias guardadas por el usuario {nombre} son: ')
                for _ in preferencias:
                    cancion_id = _.cancion_id
                    cancion = Cancion_Servicio.buscar_por_id(cancion_id)
                    nombre_cancion = cancion.nombre
                    nivel_gusto = _.nivel_gusto
                    print(f'Cancion: {nombre_cancion}, Nivel_gusto: {nivel_gusto}')
            elif opcion_2 == 6:
                nombre_cancion = input('Ingrese el nombre de la canción a ingresar: ')
                canciones = Cancion_Servicio.buscar_por_nombre(nombre_cancion)
                if not canciones or canciones is None:
                    raise ValueError('La cancion ingresada no existe.')
                cancion = canciones[0] #Toma el primer resultado
                if len(cancion_id) > 1:
                    raise ValueError('Hay mas de un resultado para la búsqueda, intente nuevamente')
                nivel_gusto = input('Ingrese el nivel de gusto: Las opciones son: "Alto", "Medio", "Bajo".')
                #preferencia_nueva = Preferencia(usuario_id, cancion_id, nivel_gusto)
                nueva_preferencia = Usuario_Servicio.agregar_preferencia_musical(usuario.id, cancion.id,nivel_gusto)
                print(f'Se agrego la preferencia {cancion.nombre}, nivel gusto {nivel_gusto}')
            elif opcion_2 == 7:
                break
            else:
                print('Ingrese una opción válida')
    elif opcion_1 == 4:
        break
    else:
        print('Ingrese una opcion válida')

                


            


        



