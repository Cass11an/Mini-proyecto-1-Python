#Variables globales
info_Equipos = []


#Funcionalidades
def validar_Nombre():
        global info_Equipos
        valido = False
        while valido == False:
            nombre = input('Ingrese el nombre del equipo: ')
            if nombre != '':
                valido = True
                return nombre.capitalize()
            else:
                valido = False
                print('El nombre no puede estar vacio')

def validar_Puntos():
    valido = False
    while valido == False:
        try:
            puntos = int(input('Ingrese los puntos obtenidos del equipo: '))
            valido = True
            return puntos
        except ValueError:
            valido = False
            print('Los puntos deben ser expresados en numeros')

def validar_Jugadores():
    nombres = []
    i = 0 
    valido = False
    while valido == False:
        try:
            jugadores = int(input('Ingrese la cantidad de jugadores a registrar en el equipo: '))
            if jugadores >= 1:
                while i < jugadores:
                    nombre = input('Ingrese el nombre del jugador: ')
                    nombre = nombre.capitalize()
                    nombres.append(nombre)
                    i += 1
                valido = True
                return nombres
            else:
                valido = False
                print('Debe registrar por lo menos un jugador')
        except ValueError:
            valido = False
            print('Debe indicar en numeros los jugadores a ingresar') 

def inEquipos(nombre):
    for i in range(len(info_Equipos)): 
        if nombre == info_Equipos[i].get('Nombre'):
            return i
    return -1
    
#Opciones del menu

#Mostrar menu
def mostrar_menu():
    opciones = ['1. Registrar equipo', '2. Actualizar puntos ', '3. Ingresar jugadores', 
                '4. Mostrar tabla de puntos ', '5. Eliminar equipo', '0. Salir']
    valido = False
    for opcion in opciones:
        print(opcion)
    
    menu = int(input('Seleccione una opcion del menu: '))
    while valido == False:
        try:
            if menu >= 0 and menu <= 5:
                valido = True
                return menu
            else:
                valido = False
                print('Debe seleccionar una opcion del menu')
        except ValueError:
            valido = False
            print('Debe seleccionar una opcion del menu en numeros')



#Registrar equipos
def registrar_equipo():
    global info_Equipos
    nombre = validar_Nombre()
    encontrado = inEquipos(nombre)

    if encontrado == -1:
        equipoNuevo = {
                    'Nombre': nombre,
                    'Puntos': validar_Puntos(),
                    'Jugadores': validar_Jugadores()
                }
        info_Equipos.append(equipoNuevo)
        return input('El equipo ha sido registrado! Presiona Enter para continuar.')
    else:
        return input('El equipo ya esta registrado!Presiona Enter para continuar.')
    

#Actualizar puntos
def actualizar_puntos(): 
    nombre = validar_Nombre()
    encontrado = inEquipos(nombre)

    if encontrado >= 0:
        puntuacion = validar_Puntos()
        info_Equipos[encontrado]['Puntos'] += puntuacion
        return input('Se ha actualizado la puntuacion. Presiona Enter para continuar.')
    else:
        return input('El equipo no se encuentra registrado. Presiona Enter para continuar.')

#Ingresar jugadores
def ingresar_jugadores():
    nombre = validar_Nombre()
    encontrado = inEquipos(nombre)

    if encontrado >= 0:
        jugadoresIncluir = validar_Jugadores() # si ya esta registrado el jugador?
        info_Equipos[encontrado]['Jugadores'].extend(jugadoresIncluir) #esto esta mal, hay que incluir cada elemento en 
        return input(f'Se han incluido los jugadores {jugadoresIncluir} en el equipo {info_Equipos[encontrado].get('Nombre')}. Presiona enter para continuar')
    
    else:    
        return input('El equipo no se encuentra registrado. Presiona Enter para continuar.')
    
#Ver tabla de posiciones
def tabla_Posiciones():
    TablaPuntos = []
    TablaPuntos = sorted(info_Equipos, key= lambda x:x['Puntos'], reverse= True)
    for tablaPunto in TablaPuntos:
        print(tablaPunto)
    
    return input('Presiona Enter para continuar.')
    
#Eliminar equipo
def eliminar_Equipo(): 
    nombre = validar_Nombre()
    encontrado = inEquipos(nombre)

    if encontrado >= 0:
        del info_Equipos[encontrado]
        return input(f'Se ha eliminado el equipo {nombre}. Presiona enter para continuar')
    else:
        return input('El equipo no se encuentra registrado. Presiona enter para continuar')
    
