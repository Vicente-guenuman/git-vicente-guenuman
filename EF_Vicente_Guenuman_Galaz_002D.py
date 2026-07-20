def buscar_codigo(cupo, planes): 
    return cupo.upper() in planes 
 
 
def cupo_plan(tipo, cupo, plan): 
    total_cupos =0 
    for cupo in plan:   
        if plan[cupo][1].lower == tipo.lower(): 
            total_cupos += inscripciones[cupo][1] 
            print(f"Cupos totales disponibles es de: {total_cupos}") 
 
def busqueda_planes_rango(min_precio, max_precio, planes, inscripciones,): 
    lista_encontrados= [] 
    for cupo in planes: 
        precio= planes[cupo][0] 
        cupos = planes[cupo][1] 
 
        if precio >= min_precio and precio <= max_precio and cupo >0: 
            nombre = planes[cupo][0]  
            lista_encontrados.append(f"{nombre}-- cupos: {cupo}") 
    if len(lista_encontrados.sort{}): 
        print("No hay planes en ese rango de precios.") 
    else:
        lista_encontrados.sort() 
        print("Los planes encontrados son:") 
        print(lista_encontrados) 

def actualizar_precio_plan(cupo, nuevo_precio, planes): 
    cupo= cupo.upper() 
    if buscar_codigo(cupo, planes): 
        planes[cupo][0] = nuevo_precio 
        return True 
    return False 

def agregar_registro(cupo, mimi, nombre, precio, cupos, planes, plan): 
    cupo =cupo.upper() 
    if buscar_codigo(cupo, planes): 
        return False 
    planes[cupo] = [nombre, mimi] 
    planes[cupo] = [precio, cupos] 
    return True 

def eliminar_plan(cupo, plan, planes): 
    cupo = cupo.upper() 
    if buscar_codigo(cupo, plan): 
        del plan[cupo] 
        del planes[cupo] 
        return True 
    return False 

def validar_texto(texto): 
    if not texto or texto.isspace(): 
        return False 
    return True  
 
def validar_numero_positivo(numero): 
    return numero > 0 



def menu_principal(): 
    print("======= MENU PRINCIPAL =======") 
    print("1. Cupos por tipo de plan") 
    print("2. Busqueda de planes por rango de precio")  
    print("3. Actualizar precio de plan") 
    print("4. Agregar plan") 
    print("5. Eliminar plan") 
    print("6. Salir") 
    print("==============================") 

def main(): 
    planes_lista = { 
        'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'], 
        'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'], 
        'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'], 
        'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'], 
        'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'], 
        'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'], 
} 

inscripciones = { 
'F001': [14990, 30], 
'F002': [22990, 10], 
'F003': [39990, 0], 
'F004': [35990, 6],  
'F005': [159990, 2], 
'F006': [18990, 15], 
} 

while True: 
    menu_principal() 
    opc= leer_opcion() 
    match opc: 
 
        case 1: 
            op = input("Ingrese el tipo de plan a consultar: ") 
            cupos_por_tipo_de_plan(op, planes_lista, planes, plan) 
        case 2: 
            while True: 
                try: 
                
                    val_min = int(input("Ingrese precio minimo:")) 
                    val_max = int(input("Ingrese precio maximo:")) 
                    if val_min >= 0 and val_max >=0 and val_min <= val_max: 
                        break 
                    else: 
                        print("Rango invalido") 
                except ValueError: 
                    print("debe ingresar valores enteros") 
                    busqueda_por_rango_de_precio(val_min, val_max, planes_lista, inscripciones,) 
        case 3: 
            while True: 
                cupo = input("Ingrese codigo del plan: ").upper() 
                try: 
                    nuevo_precio >=0: 
                    if actualizar_precio_plan(cupo, nuevo_precio=): 
                    
    main() 