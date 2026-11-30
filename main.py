import asyncio
from pyscript import document

datos = ""

pantalla = document.querySelector("#pantalla")
botones = document.querySelectorAll("#number")
operaciones = document.querySelectorAll("#operator")
punto = document.querySelector("#decimal")
borrar = document.querySelector("#delete")
regresar = document.querySelector("#reverse")
resultado = document.querySelector("#result")

while True:
    for i in botones:
        if i.matches(":active"):
            datos = datos + i.innerHTML.strip()
            pantalla.innerHTML = datos
            while i.matches(":active"):
                await asyncio.sleep(0.1)
    
    for i in operaciones:
        if i.matches(":active"):
            if (len(datos) > 0 and datos[-1].isdigit()) or (i.innerHTML.strip() == "-" and datos == ""):
                datos = datos + i.innerHTML.strip()
                pantalla.innerHTML = datos
                await asyncio.sleep(0.1)
    
    if punto.matches(":active") and len(datos) > 0:
        if datos[-1].isdigit():
            lista = []
            dato = ""

            for i, item in enumerate(datos):
                if item not in ("+", "×", "÷", "-"):
                    dato += item 
                    if i != len(datos) - 1:
                        continue

                lista.append(dato)
                dato = ""

            if "." not in lista[-1]:
                datos = datos + punto.innerHTML.strip()
                pantalla.innerHTML = datos
                await asyncio.sleep(0.1)
    
    if regresar.matches(":active"):
        datos = datos[:-1]
        pantalla.innerHTML = datos
        while regresar.matches(":active"):
            await asyncio.sleep(0.1)
    
    if borrar.matches(":active"):
        datos = ""
        pantalla.innerHTML = datos
        await asyncio.sleep(0.1)
    
    if resultado.matches(":active") and len(datos) > 1:
        lista = []
        dato = ""
        
        for i, item in enumerate(datos):
            if item not in ("+", "×", "÷", "-"):
                dato += item 
                if i != len(datos) - 1:
                    continue
            
            if dato:
                lista.append(dato)
            lista.append(item)
            dato = ""

        lista = lista[:-1]
        
        i = 0
        while i < len(lista):
            if lista[i] in ('×', '÷'):
                izq = float(lista[i - 1])
                der = float(lista[i + 1])
                
                if der == 0 and lista[i] == "÷":
                    datos = "No se puede dividir entre cero"
                    break
                
                res = izq * der if lista[i] == '×' else izq / der
                
                lista[i - 1 : i + 2] = [str(res)]
                i -= 1
            i += 1
        
        if datos != "No se puede dividir entre cero":
            if lista[0] in "-":
                respuesta = float(lista[0] + lista[1])
                i = 2 
            else:
                respuesta = float(lista[0])
                i = 1
            
            while i < len(lista):
                operador = lista[i]
                siguiente_num = float(lista[i + 1])
                
                if operador == '+':
                    respuesta += siguiente_num
                elif operador == '-':
                    respuesta -= siguiente_num
                i += 2
            
            if respuesta % 1 == 0:
                respuesta = int(respuesta)
            datos = str(respuesta).strip()
        
        pantalla.innerHTML = datos
        await asyncio.sleep(0.1)
    
    await asyncio.sleep(0.01)