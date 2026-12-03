def registrarEmpleados():
    matriz_empleados=[
    ["Empleado1"],
    ["Empleado2"],
    ["Empleado3"],
    ["Empleado4"],
]
    dias=[
        ["Lunes"],
        ["Martes"],
        ["Miercoles"],
        ["Jueves"],
        ["Viernes"]
        ]
    for  empleado in matriz_empleados:
        posicion = empleado[0]
        while True:
            try:
                nombre= input(f'Digita el nombre del  {posicion.lower()}: ')
                empleado.append(nombre)
                for dia in dias:
                    nombre_dia = dia[0]
                    while True:
                        try:
                            horas = int(input(f'digita las horas del día {nombre_dia} de {nombre}: '))
                            dia.append(horas)
                            break   
                        except ValueError:
                            print("Error, vuelve a digitar las horas del día")
                         
                break
            except ValueError:
                print("Error, vuelve a digitar el nombre del empleado")
              
    for empleado, dia in zip(dias, matriz_empleados):
            print("--------")
            print(*empleado, *dia)
if __name__ == "__main__":
    registrarEmpleados()