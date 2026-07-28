import time #para eso de que los intercambios varien en tiempo y asi
import random #para mezclar las cartas
import datetime #nos permite sacar la fecha y hora de la mejor jugada


print("")
print("¡Adivina en dónde está la reina de corazones!")
print("")
while True:
    ha_jugado = str(input("¿Ya has jugado antes? Escribe [S] para sí, [N] para no: "))
    ha_jugado = ha_jugado.lower()
    if ha_jugado == "s" or ha_jugado == "n":
        break
    else:
        print("Opción inválida, inténtalo de nuevo.")
        print("")

if ha_jugado == "n": #Aquí la idea es que si no ha jugado, le expliquemos cómo funciona
    print("")
    print("¡Bienvenido/a! Aquí va una explicación rápida del juego:")
    time.sleep(3)
    print("Se van a mostrar tres (3) cartas, y una de ellas es la Reina de Corazones.")
    time.sleep(5)
    print("Las cartas se van a mezclar (intercambiar de posiciones) varias veces, así que presta mucha atención")
    time.sleep(6)
    print("Al final debes adivinar en qué posición quedó la Reina: Izquierda [I], Centro [C] o Derecha [D].")
    time.sleep(6)
    print("¡Cada acierto te da un punto! Mucha suerte y qué disfrutes del juego.")
    time.sleep(4)
    print("")
    

while True:
    opciones = str(input("Si deseas jugar escriba [J], para ver la tabla de posiciones escriba [P], para salir escriba [S]: "))
    opciones = opciones.lower()
    if opciones == "j" or opciones == "p" or opciones == "s":
        break
    else:
        print("Lo siento, opción inválida, inténtalo de nuevo")
        print("")

if opciones == "s": 
    print("Te esperamos ver de nuevo por aquí, ¡Adiós!")
    exit()

archivos_puntajes = "posiciones.txt" #acá vamos a guardar todo (el nombre, el puntaje acumulado y la fecha)

puntos = 0
########
carta1 = [" ___ ", "|J  |", "| ♦ |", "|__J|"]
carta2 = [" ___ ", "|8  |", "| ♣ |", "|__8|"]
carta3 = [" ___ ", "|Q  |", "| ♥ |", "|__Q|"] #reina de corazones
carta4 = [" ___ ", "|A  |", "| ♣ |", "|__A|"]
carta5 = [" ___ ", "|K  |", "| ♣ |", "|__K|"]
carta6 = [" ___ ", "|A  |", "| ♦ |", "|__A|"]
carta7 = [" ___ ", "|A  |", "| ♠ |", "|__A|"]
carta8 = [" ___ ", "|3  |", "| ♠ |", "|__3|"]
carta9 = [" ___ ", "|6  |", "| ♠ |", "|__6|"]
carta10 = [" ___ ", "|9  |", "| ♣ |", "|__9|"]

baraja = [carta1, carta2, carta4, carta5, carta6, carta7, carta8, carta9, carta10]

cartainv1 = [" ___ ", "|   |", "|   |", "|___|"]
cartainv2 = [" ___ ", "|   |", "|   |", "|___|"]
cartainv3 = [" ___ ", "|   |", "|   |", "|___|"]

cartasinv = [cartainv1, cartainv2, cartainv3]

def partida(): #funcion para que salgan 2 cartas aleatorias y la reina de corazones (en posiciones aleatorias tmb)
    c1 = random.choice(baraja) #sacan una carta aleatoria de baraja
    c2 = random.choice(baraja)
    juego = random.sample([c1, c2, carta3], 3) #aqui con esas 2 cartas las junta con la reina pa que salga la partida ahora si
    return juego
def fila(listacartas): #funcion para que las cartas no se vean asi feas en una lista y que se pongan una al lado de la otra
    for i in range(4): #elciclo hace que como las cartas tienen 4 partes, se junten en una sola carta
        print(f"{listacartas[0][i]}   {listacartas[1][i]}   {listacartas[2][i]}") #esto es que las cartas se vayan armando (i es la parte de la carta y el numero es la carta en si, osea si i es 0 es el techo y asi)
def filainv(listacartasinv): 
    for i in range(4): 
        print(f"{listacartasinv[0][i]}   {listacartasinv[1][i]}   {listacartasinv[2][i]}")

#FUNCIONES PARA LA TABLA DE POSICIONES
def cargar_tabla(): #si existe el archivo, lo lee y arma un diccionario
    tabla = {}
    try:
        archivo = open(archivos_puntajes, "r")
        for linea in archivo:
            linea = linea.strip() #debemos quitar el salto de linea
            if linea == "":
                continue
            partes = linea.split(",")

            tabla[partes[0]] = [int(partes[1]), partes[2]]
        archivo.close()
    except FileNotFoundError: #Si el archivo no existe aún, se crea cuando se guarde
        pass

    return tabla

def guardar_tabla(tabla): #escribe el diccionario en el archivo, para así sobreescribirlo
    archivo = open(archivos_puntajes, "w")
    for jugador in tabla:
        archivo.write(f"{jugador},{tabla[jugador][0]},{tabla[jugador][1]}\n")

    archivo.close()

def mostrar_tabla(tabla):
    while True:
        print("")
        Modo_de_tabla = str(input("Si deseas ver el top 5, escribe [C], si deseas ver toda la tabla escribe [T]: "))
        Modo_de_tabla = Modo_de_tabla.lower()
        print("")

        if Modo_de_tabla == "c":
            print(" ------------------------------> TOP CINCO (5) <------------------------------ ")
            ordenado = sorted(tabla.items(), key=lambda x: x[1][0], reverse = True) #nos permita ordenar de mayor a menor puntaje
            for jugador, datos in ordenado[:5]:
                print(f"{jugador} / {datos[0]} puntos / El {datos[1]} fue tu mejor jugada")
            print("-------------------------------------------------------------------------------")
            break
        elif Modo_de_tabla == "t":
            print(" ---------------------------> TABLA DE POSICIONES <--------------------------- ")
            ordenado = sorted(tabla.items(), key=lambda x: x[1][0], reverse = True) #nos permita ordenar de mayor a menor puntaje
            for jugador, datos in ordenado:
                print(f"{jugador} / {datos[0]} puntos / El {datos[1]} fue la mejor jugada")
            print("-------------------------------------------------------------------------------")
            break

    else:
        print("Carácter inválido, inténtalo de nuevo. ")
        
def despedida():
    tabla[nombre] = [puntos, mejor_fecha]
    guardar_tabla(tabla)
    print("")
    print("Te esperamos ver de nuevo por aquí, ¡Adiós!")
        


#---------------------- funcionamiento del juego desde aqui
print("")
nombre = str(input("¿Cuál es tu nombre?: "))

tabla = cargar_tabla()

if nombre in tabla:
    puntos = tabla[nombre][0]
    mejor_fecha = tabla[nombre][1]

    print(f"¡Bienvenido/a de nuevo, {nombre}! Ya tiene {puntos} puntos acumulados y tu mejor jugada fue el {mejor_fecha}.")
else:
    mejor_fecha = "Aún no tienes una mejor jugada"
    

while opciones != "s":
    if opciones == "j":
        print("")
        print(f"Hola {nombre}, ¿estás listo/a?")
        input("Presiona ENTER cuando te sientas preparado...")
        
        juego = partida()
        fila(juego) #aqui imprime las cartas en fila
        print("")
        print("Iniciando la partida, recuerda izquierda[I], centro[C], derecha[D]")
        time.sleep(3)

        numeros = [5, 6, 7, 8, 9, 10, 11]
        for i in range(random.choice(numeros)):
            posicion = random.randint(0, 5)
            if posicion == 0:
                time.sleep(2)
                postemp = juego[0]#postemp es posicion temporal, esto es un cambio de variable para que las cartas se muevan
                juego[0] = juego[1]
                juego[1] = postemp
                print("Intercambiando izquierda con centro")
            elif posicion == 1:
                time.sleep(2.5)
                postemp = juego[1]
                juego[1] = juego[2]
                juego[2] = postemp
                print("intercambiando Centro con Derecha")
            elif posicion == 2:
                time.sleep(3)
                postemp = juego[0]
                juego[0] = juego[2]
                juego[2] = postemp
                print("intercambiando Derecha con Izquierda")
            elif posicion == 3:
                time.sleep(1.5)
                postemp = juego[1]
                juego[1] = juego[0]
                juego[0] = postemp
                print("Intercambiando Centro con Izquierda")
            elif posicion == 4:
                time.sleep(1)
                postemp = juego[2]
                juego[2] = juego[1]
                juego[1] = postemp
                print("intercambiando Derecha con Centro")
            elif posicion == 5:
                time.sleep(1.7)
                postemp = juego[2]
                juego[2] = juego[0]
                juego[0] = postemp
                print("intercambiando Izquierda con Derecha")
        time.sleep(2)
        filainv(cartasinv) #aqui imprime las cartas invertidas en fila
        posicioncor = juego.index(carta3)
        if posicioncor == 0:
            posicioncor = "I"
        elif posicioncor == 1:
            posicioncor = "C"
        elif posicioncor == 2:
            posicioncor = "D"
        posicioncor = posicioncor.lower()

        #ya aqui es si el jugador gana o pierde
        print("")
        posicionjug = str(input("¿En qué posición se encuentra la Reina de Corazones? izquierda[I], centro[C] ó derecha [D]: ")) #posición que dijo el jugador
        posicionjug = posicionjug.lower()
        if posicionjug == posicioncor:
            puntos = puntos + 1
            
            #VEAMOS SI LOS PUNTOS SUPERARON SU PROPIO RÉCORD
            
            if puntos > tabla.get(nombre, [0, mejor_fecha])[0]:
                mejor_fecha = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            tabla[nombre] = [puntos, mejor_fecha]

            guardar_tabla(tabla)
            print("")
            print("¡Vaya..., lo conseguiste! Tóma un punto :)")
            print("")
            
            fila(juego)

            print("")
            volver = str(input("¿Quieres volver a jugar? escribe [J] para seguir, [P] para ver la tabla de posiciones,[N] para salir: "))
            volver = volver.lower()
            if volver == "j":
                opciones = "j"
            elif volver == "p":
                opciones = "p"
            elif volver == "n":
                despedida()
                break

        elif posicionjug != posicioncor:
            print("")
            print(":( Esta vez no lo lograste, pero no te rindas. Las posiciones eran: ")
            print("")
            fila(juego)
            print("")
            volver = str(input("¿Quieres volver a jugar? escribe [J] para seguir, [P] para ver la tabla de posiciones,[N] para salir: "))
            volver = volver.lower()
            if volver == "j":
                opciones = "j"
            elif volver == "p":
                opciones = "p"
            elif volver == "n":
                despedida()
                breaj

            else:
                break
        else:
            volver = str(input("Lo siento, opción no encontrada, escribe [J] para seguir, [P] para ver la tabla de posiciones,[N] para salir: "))
            volver = volver.lower()
            if volver == "j":
                opciones = "j"
            elif volver == "p":
                opciones = "p"
            elif volver == "n":
                despedida()
                break
            else:
                break
                
    elif opciones == "p":
        tabla[nombre] = [puntos, mejor_fecha] 
        guardar_tabla(tabla)
        mostrar_tabla(tabla)

        
        print("")
        volver = str(input("¿Quieres volver a jugar? escribe [J] para seguir, [P] para ver la tabla de posiciones,[N] para salir: "))
        volver = volver.lower()
        if volver == "j":
            opciones = "j"
        elif volver == "p":
            opciones = "p"
        elif volver == "n":
            despedida()
            break
            
    else:
        print("Opción no encontrada, vuelve a correr el programa :(")
        opciones = "s"
