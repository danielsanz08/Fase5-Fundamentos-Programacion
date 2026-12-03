def registrarEmpleados():
    """Registra el nombre del empleado y sus 5 horas respectivas"""
    matriz_empleados=[
    [],
    [],
    [],
    []
    ]
    
    contadorEmpleado=1
    for empleado in matriz_empleados:
        while True: #Este while recorre cada sublista
            while True: # este while hace que se repita hasta que digite correctamente el nombre
                nombre= input(f'Digita el nombre del empleado {contadorEmpleado}: ')
                if nombre.isalpha(): #isalpha() es un metodo que verifica que contenta letras la variable
                    contadorEmpleado+=1
                    empleado.append(nombre)
                    break
                else:
                    print("Error")
            contadorHoras=1
            while contadorHoras<=5:
                try:
                    hora= int(input(f'Digita las horas trabajadas en el día {contadorHoras}: '))
                    contadorHoras+=1
                    empleado.append(hora)
                    
                except ValueError:
                    print("Error, digita numeros por favor")
            break
    return matriz_empleados


def sumar_total(matriz):
    resultado =[]
    for empleado in matriz:
        total= sum(empleado[1:]) #suma desde la posicion 1 ya que en esa posicion, inicia las  horas
        resultado.append(total)
    return resultado
        
def clasificar(total):
    """Se usa darle una clasificacion segun el resultado
    
        se usa return para  poderlo usar afuera de este metodo"""
    if total >40:
        return "Sobretiempo"
    elif total <=0:
        return "Vacio"
    else:
        return "Horario estandar"                

if __name__ == "__main__":
    datosREgistrados=registrarEmpleados()#esta variable recibe el resultado de la funcion registrarEmpleados()
    totales=sumar_total(datosREgistrados) #esta variable recibe el resultado de la funcion sumarTotal() y que funcione en base al resultado de datosRegistrados
    for empleado, total in zip(datosREgistrados, totales): #este bucle mezcla 2 listas con zip
        """ este for recorre 2 listas para imprimir el nombre y el total de horas"""
        clasificacion=clasificar(total)
        print(f'{empleado[0]}: {total}, {clasificacion}')