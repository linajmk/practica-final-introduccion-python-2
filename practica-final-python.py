
    

#Paso 1: Solicitar al usuario las medidas de la pieza en cms

medidas_cm = float(input("Por favor ingresar las medidas de la pieza en cm "))



#Paso 2: Convertir las medidas de cms a pulgadas

medidas_in = medidas_cm/2.54



#Paso 3: Mostrar las medidas convertidas a pulgadas para el usuario

#La forma normal
print("Las medidas en pulgadas de la pieza ingresada son: ", medidas_in, "in")

#Con función para dejar sólo una cantidad de decimales después de la coma
print("Las medidas en pulgadas de la pieza ingresada son: ", f"{medidas_in:.4f}", "in")