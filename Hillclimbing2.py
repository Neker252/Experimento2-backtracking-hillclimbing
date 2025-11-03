import copy
from random import randrange
import random
import time

class board():
    def __init__(self, n):
        self.n = n
        self.board= [[0 for i in range (0,self.n)] for j in range (0,self.n)]
        for i in range(0, n):
            while 1:
                rand_row = random.randint(0,n-1)
                rand_col = i
                #place each queen in separate column
                if self.board[rand_row][rand_col] == 0:
                    self.board[rand_row][rand_col] = 'Q'
                    break

#Function to print a state in NXN board
def printState(state, n):
        for i in range(n):
            result = ""
            for j in range(n):
                result += str(state[i][j])+" "
            print(result)
        print("")
        
def calculateHeuristics(tboard,n):
    cost = 0
    for i in range(0,n):
        for j in range(0,n):
            if tboard.board[i][j]=='Q':
                for k in range(j+1,n): #check row
                    if tboard.board[i][k] == 'Q' :
                        cost+=1
                #check diagonals
                i1,j1=i+1,j+1
                while (i1<n and j1<n):
                    if tboard.board[i1][j1] == 'Q':
                        cost+=1
                    i1+=1
                    j1+=1
                i1,j1=i-1,j+1
                while (i1>=0 and j1<n):
                    if tboard.board[i1][j1] == 'Q':
                        cost+=1
                    i1-=1
                    j1+=1                
    return cost

def calculateMinBoard(tboard,n):
    list1 = []
    minCost=calculateHeuristics(tboard,n)
    for i in range(0,n):
        for j in range(0,n):
            if tboard.board[j][i]=='Q':
                for i1 in range(0,n):
                        #try different combinations by moving a queen in the same column
                        if tboard.board[i1][i]!='Q' :
                            newBoard = copy.deepcopy(tboard)
                            newBoard.board[j][i]=0
                            newBoard.board[i1][i]='Q'
                            cost=calculateHeuristics(newBoard, n)
                            if cost < minCost:
                                list1.clear()
                                minCost = cost
                                list1.append([i1,i])
                            elif cost == minCost:
                                list1.append([i1,i])
    
    return list1,minCost

# Function for steepest-ascent hill climbing
def hill_climbing(board,n,iterationCount):
    steps=0
    val = calculateHeuristics(board,n)
    if (iterationCount < 4):
        print('The search sequence for random configuration: ', iterationCount + 1)
        stepCnt = 0
    while 1:
        if (iterationCount < 4):
            printState(board.board, n)
            stepCnt += 1
        if val == 0:
            break
        else:
            steps += 1
            list1,cost = calculateMinBoard(board,n)
            if val <= cost or len(list1) == 0:
                break
            else:
                random_index = randrange(0,len(list1))                           
                index = list1[random_index]
                val = cost
                for i in range (0,n):
                        board.board[i][index[1]]=0
                board.board[index[0]][index[1]]='Q'

    if (iterationCount < 4):
        if val == 0:    #print whether success or failure
            print("Success")
        else:
            print("Failure")
        print('Number of Steps: ',stepCnt-1)
        print('----------------')
    if val == 0:
        return 1, steps
    return 0, steps

# Nueva función para el Experimento 2: Consistencia de resultados
def experimento_consistencia():
    print("\n" + "="*60)
    print("EXPERIMENTO 2: CONSISTENCIA DE RESULTADOS")
    print("="*60)
    
    n = 8  # Definir n localmente para el experimento
    num_ejecuciones = 10
    
    print(f"Ejecutando Hill-Climbing {num_ejecuciones} veces para n = {n}")
    print("\nANÁLISIS DE HILL-CLIMBING:")
    print("-" * 40)
    
    # Estructuras para almacenar datos de la tabla
    tabla_datos = []
    tiempos = []
    iteraciones_lista = []
    soluciones_encontradas = []
    estados_iniciales = []
    exitos = 0
    fallos = 0
    
    # Diccionario para mapear soluciones únicas a letras (Solución A, B, C, etc.)
    soluciones_dict = {}
    contador_soluciones = 0
    letras_soluciones = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
    
    for i in range(num_ejecuciones):
        print(f"\n--- Ejecución {i+1} ---")
        
        # Registrar estado inicial
        b = board(n)
        estado_inicial = copy.deepcopy(b.board)
        estados_iniciales.append(estado_inicial)
        
        print("Estado inicial:")
        printState(estado_inicial, n)
        heuristica_inicial = calculateHeuristics(b, n)
        print(f"Heurística inicial: {heuristica_inicial}")
        
        # Medir tiempo de ejecución
        inicio = time.time()
        resultado, pasos = hill_climbing(b, n, 100)  # Usamos un índice alto para no imprimir secuencias
        fin = time.time()
        
        tiempo_ejecucion = fin - inicio
        tiempos.append(tiempo_ejecucion)
        iteraciones_lista.append(pasos)
        
        # Registrar solución encontrada
        solucion_final = copy.deepcopy(b.board)
        heuristica_final = calculateHeuristics(b, n)
        
        # Convertir solución a string para comparar
        sol_str = ''.join(str(cell) for row in solucion_final for cell in row)
        
        # Identificar si es una solución nueva
        if sol_str not in soluciones_dict:
            soluciones_dict[sol_str] = letras_soluciones[contador_soluciones]
            contador_soluciones += 1
        
        nombre_solucion = soluciones_dict[sol_str]
        soluciones_encontradas.append((solucion_final, heuristica_final, nombre_solucion))
        
        # Agregar datos a la tabla
        tabla_datos.append({
            'ejecucion': i+1,
            'tiempo': tiempo_ejecucion,
            'iteraciones': pasos,
            'solucion': nombre_solucion,
            'heuristica_final': heuristica_final,
            'exito': resultado == 1
        })
        
        print(f"Estado final (heurística: {heuristica_final}):")
        printState(solucion_final, n)
        print(f"Tiempo de ejecución: {tiempo_ejecucion:.6f} segundos")
        print(f"Pasos realizados: {pasos}")
        print(f"Solución encontrada: {nombre_solucion}")
        print(f"Resultado: {'ÉXITO' if resultado == 1 else 'FRACASO'}")
        
        if resultado == 1:
            exitos += 1
        else:
            fallos += 1
    
    # IMPRIMIR TABLA
    print("\n" + "="*80)
    print("TABLA DE RESULTADOS - HILL CLIMBING (n=8)")
    print("="*80)
    print(f"{'Ejecución':<12} {'Tiempo (s)':<12} {'Iteraciones':<12} {'Solución':<15} {'Heurística':<12} {'Estado':<10}")
    print("-" * 80)
    
    for dato in tabla_datos:
        estado_str = "Éxito" if dato['exito'] else "Fracaso"
        print(f"{dato['ejecucion']:<12} {dato['tiempo']:<12.6f} {dato['iteraciones']:<12} {dato['solucion']:<15} {dato['heuristica_final']:<12} {estado_str:<10}")
    
    # Cálculos estadísticos
    tiempo_promedio = sum(tiempos) / len(tiempos)
    tiempo_desv = (sum((t - tiempo_promedio) ** 2 for t in tiempos) / len(tiempos)) ** 0.5
    iteraciones_promedio = sum(iteraciones_lista) / len(iteraciones_lista)
    iteraciones_desv = (sum((i - iteraciones_promedio) ** 2 for i in iteraciones_lista) / len(iteraciones_lista)) ** 0.5
    
    print("-" * 80)
    print(f"{'Promedio':<12} {tiempo_promedio:<12.6f} {iteraciones_promedio:<12.1f} {'-':<15} {'-':<12} {'-':<10}")
    print(f"{'Desv. Est.':<12} {tiempo_desv:<12.6f} {iteraciones_desv:<12.1f} {'-':<15} {'-':<12} {'-':<10}")
    
    # RESUMEN PARA COPIAR EN TU TABLA
    print("\n" + "="*60)
    print("RESUMEN PARA LA TABLA SOLICITADA:")
    print("="*60)
    print("| Ejecución | Hill Climbing |")
    print("|           | Tiempos (s) | Iteraciones | Solución encontrada |")
    print("|-----------|-------------|-------------|---------------------|")
    
    for i in range(num_ejecuciones):
        print(f"| {i+1:<9} | {tiempos[i]:<11.3f} | {iteraciones_lista[i]:<11} | Solución {soluciones_encontradas[i][2]:<5} |")
    
    print("| ...       | ...         | ...         | ...                 |")
    print(f"| {num_ejecuciones:<9} | {tiempos[-1]:<11.3f} | {iteraciones_lista[-1]:<11} | Solución {soluciones_encontradas[-1][2]:<5} |")
    print("|-----------|-------------|-------------|---------------------|")
    print(f"| Promedio  | {tiempo_promedio:<11.3f} | {iteraciones_promedio:<11.1f} | -                   |")
    print(f"| Desv. Est.| {tiempo_desv:<11.3f} | {iteraciones_desv:<11.1f} | -                   |")
    
    # Análisis de resultados adicional
    print("\n" + "="*60)
    print("ANÁLISIS COMPLETO")
    print("="*60)
    
    # 1. Estados iniciales
    print("\n1. ESTADOS INICIALES:")
    print("¿El estado inicial es aleatorio o fijo?")
    print("RESPUESTA: Los estados iniciales son ALEATORIOS (se generan nuevos en cada ejecución)")
    
    # 2. Variabilidad en soluciones
    print("\n2. VARIABILIDAD EN SOLUCIONES ENCONTRADAS:")
    soluciones_unicas = len(soluciones_dict)
    print(f"Número de soluciones únicas encontradas: {soluciones_unicas}")
    print("Soluciones encontradas:", ", ".join([f"Solución {sol}" for sol in set(soluciones_dict.values())]))
    print(f"¿Encuentra siempre la misma solución o diferentes?")
    if soluciones_unicas == 1:
        print("RESPUESTA: Siempre encuentra la MISMA solución")
    else:
        print("RESPUESTA: Encuentra DIFERENTES soluciones")
    
    # 3. Variabilidad en tiempos
    print("\n3. VARIABILIDAD EN TIEMPOS DE EJECUCIÓN:")
    tiempo_min = min(tiempos)
    tiempo_max = max(tiempos)
    
    print(f"Tiempo mínimo: {tiempo_min:.6f} segundos")
    print(f"Tiempo máximo: {tiempo_max:.6f} segundos")
    print(f"Tiempo promedio: {tiempo_promedio:.6f} segundos")
    print(f"Desviación estándar: {tiempo_desv:.6f} segundos")
    print(f"¿Cuánta variación hay en el tiempo de solución?")
    print(f"RESPUESTA: Hay una variación de {tiempo_max-tiempo_min:.6f} segundos entre ejecuciones")
    
    # 4. Selección entre vecinos
    print("\n4. SELECCIÓN ENTRE VECINOS:")
    print("¿La selección entre vecinos igualmente buenos es aleatoria?")
    print("RESPUESTA: SÍ, cuando hay múltiples vecinos con la misma heurística,")
    print("           se selecciona aleatoriamente entre ellos")
    
    # 5. Estadísticas de éxito
    print("\n5. ESTADÍSTICAS DE ÉXITO:")
    print(f"Éxitos: {exitos}/{num_ejecuciones} ({exitos/num_ejecuciones*100:.1f}%)")
    print(f"Fallos: {fallos}/{num_ejecuciones} ({fallos/num_ejecuciones*100:.1f}%)")
    
    # 6. Determinismo vs Aleatoriedad
    print("\n6. DETERMINISMO VS ALEATORIEDAD:")
    print("El algoritmo Hill-Climbing es:")
    if soluciones_unicas == 1 and tiempo_desv < 0.001:
        print("PREDECIBLE - Mismo resultado y tiempo similar en cada ejecución")
    else:
        print("NO DETERMINÍSTICO - Diferentes resultados o tiempos variables")
        print("Factores de aleatoriedad:")
        print("- Estado inicial aleatorio")
        print("- Selección aleatoria entre vecinos igualmente buenos")
    
    return tabla_datos, tiempos, iteraciones_lista, soluciones_encontradas

# Función principal simplificada para el experimento
def main():
    # Ejecutar solo el experimento de consistencia
    experimento_consistencia()

if __name__ == "__main__":
    main()