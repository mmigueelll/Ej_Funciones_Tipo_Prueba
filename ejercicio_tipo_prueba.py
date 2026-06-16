print("Programa iniciado")

def mostrar_menu(): # PASO 2: FUNCION QUE MUESTAR EL MENÚ
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Agregar solicitud")
    print("2. Buscar soliciud")
    print("3. Eliminar solicitud")
    print("4. Actualizar estado de solicitudes")
    print("5. Mostrar solicitudes")
    print("6. Salir")

def leer_opcion(): # PASO 3: FUNCION QUE PIDE LA OPCIÓN DEL MENÚ
    while True:
        try:
            opcion = int(input("Ingrese la opcion que desee (1-6): "))
            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Error! debe ingresar una opción entre 1 y 6")
        except:
            print("Error! debe ingresar un número entero0")

def validar_id_solicitud(valor): #PASO 4: FUNCION QUE VALIDA LA SOLICITUD
    if len(valor) >= 6 and " " not in valor:
        return True
    return False

def validar_nombre_equipo(valor): #PASO 4.1: FUNCION QUE VALIDA EL NOMBRE 
    if len(valor) >= 4 and " " not in valor:
        return True
    return False

def validar_area(valor): #PASO 4.2: FUNCION QUE VALIDA EL AREA
    if valor.upper() in ("S","R","M"):
        return True
    return False

def validar_prioridad(valor): #PASO 4.3: VALIDA SI PUEDE TRASFORMAR LA PRIORIDAD A ENTERO Y ES ENTRE 1 Y 5
    try:
        prioridad = int(valor)
        if prioridad >= 1 and prioridad <= 5:
            return True
        return False
    except:
        return False

def validar_costo_estimado(valor): #PASO 4.4: VALIDA SI PUEDE TRASFORMAR LA PRIORIDAD A DECIMAL Y ES MAYOR A 0
    try:
        costo = float(valor)
        if costo > 0:
            return True
        return False
    except:
        return False

def buscar_registro(registros, id_solicitud): #PASO 5: FUNCION QUE BUSCA EN LISTA REGISTROS, EL VALOR (ID_SOLICITUD) Y RETORNA CUÁL ES SU POSICIÓN
    for posicion in range(len(registros)):
#   for registro,posicion in enumerate(registros) es una opcion SI necesitasemos el valor, pero solo necesitamos la posicion    
        if registros[posicion]["id_solicitud"] == id_solicitud:
            return posicion
    return -1

def agregar_registro(registros:list): #PASO 6: SOLICITAR REGISTRO DE CADA COSA 
    while True:
        id_solicitud = input("Ingree ID solicitud: ")
        if not validar_id_solicitud(id_solicitud):
            print("Error: ID inválido")
            continue
        if buscar_registro(registros, id_solicitud) != -1:
            print("Error: ID ya existe")
            continue
        break
    while True:
        nombre_equipo = input("Ingrese nombre del equipo: ")
        if validar_nombre_equipo(nombre_equipo):
            break
        print("Error: Nombre inválido")
    while True:
        area = input("Ingrese area (S/R/M): ")
        if validar_area(area):
            area = area.upper()
            break
        print("Error: Área inválida")
    while True:
        prioridad = input("Ingrese prioridad (1-5): ")
        if validar_prioridad(prioridad):
            prioridad = int(prioridad)
            break
        print("Error: prioridad inválida")
    while True:
        costo = input("Ingrese costo estimado: ")
        if validar_costo_estimado(costo):
            costo = float(costo)
            break
        print("Error: costo inválido")
    solicitud = {  # CREACIÓN DEL DICCIONARIO
        "id_solicitud": id_solicitud,
        "nombre_equipo": nombre_equipo,
        "area": area,
        "prioridad": prioridad,
        "costo_estimado": costo,
        "estado": False
    }
    registros.append(solicitud) # SE GUARDA EL DICCIONARIO EN LA LISTA
    print("Solicitud agregada correctamente")

def eliminar_registro(registros:list,id_solicitud): #PASO 7: FUNCION QUE BUSCA LA POSICION DEL VALOR Y LO ELIMINA
    posicion = buscar_registro(registros, id_solicitud)
    if posicion == -1:
        print("Solicitud no encontrada")
    else:
        registros.pop(posicion)
        print("Solicitud eliminada correctamente")

def actualizar_estado(registros): #PASO 8: FUNCION QUE ACTUALIZA EL ESTADO SEGUN LA PRIORIDAD
    for registro in registros:
        if registro["registro"] >= 4:
            registro["estado"] = True
        else:
            registro["estado"] = False
    print("Estados actualizados correctamente")

def mostrar_registro(registros): #PASO 9: MUESTRA CADA VALOR ACTUALIZADO 
    if len(registros) == 0:
        print("No existen solicitudes registradas")
        return
    for registro in registros:
        print("\n-------------------")
        print("ID:", registro["id_solicitud"])
        print("Equipo:", registro["nombre_equipo"])
        print("Área:", registro["area"])
        print("Prioridad:", registro["prioridad"])
        print("Costo estimado:", registro["costo_estimado"])
        print("Estado:",registro["estado"])

registros = [] # PASO 1: lista principal de registros
while True:
    mostrar_menu()
    opcion = leer_opcion()
    if opcion == 1:
        agregar_registro(registros)
    elif opcion == 2:
        id_solicitud = input("Ingrese ID a buscar: ")
        posicion = buscar_registro(registros, id_solicitud)
        if posicion == -1:
            print("Solicitud no encontrada")
        else:
            print("Solicitud encontrada en la posición:", posicion)
    elif opcion == 3:
        id_solicitud = input("Ingrese ID a eliminar: ")
        eliminar_registro(registros,id_solicitud)
    elif opcion == 4:
        actualizar_estado(registros)
    elif opcion == 5:
        mostrar_registro(registros)
    else:
        print("Programa finalizado, adiosito")
        break