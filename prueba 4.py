opc = 0
canciones = {}
titulo = ''
titulo_validado = False




def validar_cancion(titulo,titulo_validado):
    if titulo.strip != '':
        return titulo_validado == True
    else:
        return titulo_validado == False
    




def mostrar_menu():
    if opc :
        print('''MENU PRINCIPAL
              1-Agregar Cancion
              2-Buscar cancion
              3-Eliminar cancion
              4-Actualizar favoritas
              5-Mostrar canciones
              6-salir''')
       
def agregar_cancion():
    titulo == input('ingrese titulo')
    validar_cancion(titulo)
    if titulo_validado == True:
        try:
            duracion = int(input('ingrese duracion'))
            if duracion == 0:
                    print('error , la cancion no puede durar 0 segundos')
        except ValueError:
                print('error , ingrese un numero entero')




