#ejercicio 1 salario 
salario = 1500000
retencion = float(salario * 0.18)
bonificacion = float(salario * 0.013)
total = salario - retencion + bonificacion
print(f"El salario es: {salario} su retencion es: {retencion} y su bonificacion es: {bonificacion} y su total {total:,}")
#ejercicio 2 cancha 
area_cancha = 135
aumento_cancha = float(area_cancha * 0.20)
total_cancha = area_cancha + aumento_cancha
print(f"el area de la cancha es de:{area_cancha} y su aumento es de: {aumento_cancha} y su total es de: {total_cancha}")
# ejercicio 3 ibague desempleo 
desempleo_ibague = 10
aumento_desempleo = float(desempleo_ibague * 0.095)
disminucion_desempleo = float(desempleo_ibague * 0.015)
total_desempleo = desempleo_ibague + aumento_desempleo - disminucion_desempleo
print("el desempleo en ibague es :",desempleo_ibague,"el aumento es de :",aumento_desempleo,"la disminicion es de :",disminucion_desempleo,"su total es:", total_desempleo)

# ejercicio 4 area terreno  
area_inicial=1000
area_reducida=float(area_inicial*0.10)
area_adicional=float(area_inicial*0.50)
area_final=area_inicial-area_reducida+area_adicional
print("el area inicial es :",area_inicial,"el area reducida es :",area_reducida,"el area adicional es :",area_adicional,"el area final es :",area_final)
# ejercicio 5  minutos 
minutos = int(input("Ingrese la cantidad de minutos: "))
horas = minutos // 60
min_restantes = minutos % 60
print(f"{minutos} minutos equivalen a {horas} horas y {min_restantes} minutos.")

# ejercicio 6 horas a minutos 
horas= int(input("ingrese una hora:"))
minutos=horas*60
print(f"{horas} horas equivalen a {minutos} minutos.")

# ejercicio 7 quintal 
quintales = float(input("Ingrese la cantidad de quintales: "))
kilogramos = quintales * 100
print(f"\n{quintales} quintal(es) equivalen a {kilogramos} kilogramos.")
