#FitPass
planes = []
inscripciones = []

def menu():
    print("============== MENÚ PRINCIPAL ==============")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio ")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("===========================================")

def leer_opcion():
        try:
            opc = int(input("Ingrese una opcion: "))
            if opc < 1 or opc > 6 :
                print("Ingrese una opcion valida.")
            else:
                return opc
        except ValueError:
            print("Ingrese un numero entero valido.")

def nombre_plan(plan):
    if plan.strip() != "":
        return True
    return False

def tipo_plan(tipo):
    if duracion_meses() <= 2:
        tipo == "mensual"
    elif 3 >= duracion_meses():
        tipo == "trimestral"
    
def tipo_plan(tipo):
    try:
        tipo = str(input("Ingrese el tipo de plan a consultar: ")).lower
        if tipo == "mensual" or tipo == "trimestral" or tipo == "anual":
            pass
            #revisar diccionario
        else:
            print("no se encontro el plan.")
    except ValueError:
        print("Debe ingresar un plan valido")

def duracion_meses(meses):
    try:
        meses = int(input("Ingrese duracion del plan (meses): "))
        if meses > 0:
            return meses 
        else:
            print("Ingrese un numero mayor a 0.")
    except ValueError:
        print("Ingrese solo numero.")

def acceso_piscina():
    acceso = str(input("¿Incluye acceso a piscina? (s/n): "))
    if acceso == "s":
        return True
    else:
        return False
    
def incluye_clases():
    clases = str(input("¿Incluye clases grupales? (s/n): "))
    if clases == "s":
        return True 
    else:
        return False
    
def horario():
    if horario.strip != "":
        return True
    return False

def cupos_por_tipo_de_plan(planes):
    tipo_plan()

def busqueda_de_planes_por_rango():
    pass

def actualizar_precio_plan():
    pass

def agregar_plan(planes,Inscripciones):
    plan = str(input("Ingrese codigo del plan: "))
    nombre_plan()


def eliminar_plan():
    pass

def programa():
    while True:
        menu()
        opc = leer_opcion()
        if opc == 1:
            cupos_por_tipo_de_plan()
        elif opc == 2:
            pass
        elif opc == 3:
            pass
        elif opc == 4:
            pass 
        elif opc == 5:
            pass
        elif opc == 6:
            print("Programa finalizado")
            break
programa()
