for anio in range(2000,2101):
    if anio % 400 == 0 or (anio % 4 == 0 and anio % 100 != 0):
        print(anio)
        