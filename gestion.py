import funciones as func
import os #para poder manipular la consola
menu = -1

while menu != 0:
    menu = func.mostrar_menu()
    os.system('cls')
    
    match menu:
        case 0: print('Saliendo. Vuelva pronto!')
        case 1: func.registrar_equipo()
        case 2: func.actualizar_puntos()
        case 3: func.ingresar_jugadores()
        case 4: func.tabla_Posiciones()
        case 5: func.eliminar_Equipo()
    os.system('cls')
