"""
The nqueens problem is of placing N queens on a N * N
chess board such that no queen can attack any other queens placed
on that chess board.
This means that one queen cannot have any other queen on its horizontal, vertical and
diagonal lines.

Experimento 2: Consistencia de resultados 
● Ejecutar cada algoritmo 10 veces para n = 8 
● Registrar variabilidad en tiempo y soluciones encontradas 
● Analizar determinismo vs. aleatoriedad.
"""

from __future__ import annotations
import time
import copy

# Variables globales para el análisis
execution_times = []
solutions_found = []
first_solutions = []
nodes_explored_list = []


def is_safe(board: list[list[int]], row: int, column: int) -> bool:
    """
    This function returns a boolean value True if it is safe to place a queen there
    considering the current state of the board.
    """
    n = len(board)  # Size of the board

    # Check if there is any queen in the same upper column,
    # left upper diagonal and right upper diagonal
    return (
        all(board[i][j] != 1 for i, j in zip(range(row), [column] * row))
        and all(
            board[i][j] != 1
            for i, j in zip(range(row - 1, -1, -1), range(column - 1, -1, -1))
        )
        and all(
            board[i][j] != 1
            for i, j in zip(range(row - 1, -1, -1), range(column + 1, n))
        )
    )


def solve(board: list[list[int]], row: int, track_solutions: bool = True, nodes_counter: list[int] = None) -> bool:
    """
    Modified solve function to track solutions and count nodes explored.
    """
    if nodes_counter is not None:
        nodes_counter[0] += 1  # Count this node
    
    if row >= len(board):
        """
        If the row number exceeds N, we have a board with a successful combination
        and that combination is appended to the solution list.
        """
        if track_solutions:
            # Store a deep copy of the solution
            solution.append(copy.deepcopy(board))
        return True
    
    solution_found = False
    for i in range(len(board)):
        """
        For every row, it iterates through each column to check if it is feasible to
        place a queen there.
        """
        if is_safe(board, row, i):
            board[row][i] = 1
            if solve(board, row + 1, track_solutions, nodes_counter):
                solution_found = True
                if not track_solutions:
                    # If we're just checking for first solution, return immediately
                    return True
            board[row][i] = 0
    
    return solution_found


def printboard(board: list[list[int]]) -> None:
    """
    Prints the boards that have a successful combination.
    """
    for i in range(len(board)):
        for j in range(len(board)):
            if board[i][j] == 1:
                print("Q", end=" ")  # Queen is present
            else:
                print(".", end=" ")  # Empty cell
        print()


def run_experiment(n: int, num_executions: int = 10):
    """
    Ejecuta el experimento múltiples veces y analiza la consistencia.
    """
    global solution, execution_times, solutions_found, first_solutions, nodes_explored_list
    
    print(f"=== EXPERIMENTO: {num_executions} ejecuciones para n = {n} ===\n")
    
    for execution in range(num_executions):
        print(f"--- Ejecución {execution + 1} ---")
        
        # Reiniciar variables para cada ejecución
        solution = []
        board = [[0 for i in range(n)] for j in range(n)]
        nodes_counter = [0]  # Usamos lista para pasar por referencia
        
        # Medir tiempo de ejecución
        start_time = time.time()
        solve(board, 0, track_solutions=True, nodes_counter=nodes_counter)
        end_time = time.time()
        
        execution_time = end_time - start_time
        execution_times.append(execution_time)
        solutions_found.append(len(solution))
        nodes_explored = nodes_counter[0]
        nodes_explored_list.append(nodes_explored)
        
        # Guardar la primera solución encontrada
        if solution:
            first_solutions.append(copy.deepcopy(solution[0]))
        
        print(f"Tiempo: {execution_time:.6f} segundos")
        print(f"Nodos explorados: {nodes_explored}")
        print(f"Soluciones encontradas: {len(solution)}")
        
        # Mostrar primera solución (opcional, comentar para n grandes)
        if solution and n <= 8:
            print("Primera solución encontrada:")
            printboard(solution[0])
            print()
    
    analyze_results(n, num_executions)


def analyze_results(n: int, num_executions: int):
    """
    Analiza los resultados del experimento.
    """
    print("\n=== ANÁLISIS DE RESULTADOS ===")
    
    # Análisis de tiempos
    avg_time = sum(execution_times) / len(execution_times)
    min_time = min(execution_times)
    max_time = max(execution_times)
    
    print(f"\n1. ANÁLISIS DE TIEMPOS:")
    print(f"   - Tiempo promedio: {avg_time:.6f} segundos")
    print(f"   - Tiempo mínimo: {min_time:.6f} segundos")
    print(f"   - Tiempo máximo: {max_time:.6f} segundos")
    print(f"   - Variabilidad: {((max_time - min_time) / avg_time * 100):.2f}%")
    
    # Análisis de nodos explorados
    avg_nodes = sum(nodes_explored_list) / len(nodes_explored_list)
    min_nodes = min(nodes_explored_list)
    max_nodes = max(nodes_explored_list)
    
    print(f"\n2. ANÁLISIS DE NODOS EXPLORADOS:")
    print(f"   - Nodos promedio: {avg_nodes:.0f}")
    print(f"   - Nodos mínimo: {min_nodes}")
    print(f"   - Nodos máximo: {max_nodes}")
    print(f"   - Consistencia en nodos: {all(x == nodes_explored_list[0] for x in nodes_explored_list)}")
    
    # Análisis de soluciones
    print(f"\n3. ANÁLISIS DE SOLUCIONES:")
    print(f"   - Número de soluciones por ejecución: {solutions_found[0]}")
    print(f"   - Consistencia en número de soluciones: {all(x == solutions_found[0] for x in solutions_found)}")
    
    # Análisis de determinismo
    print(f"\n4. ANÁLISIS DE DETERMINISMO:")
    
    # Verificar si siempre encuentra la misma primera solución
    consistent_first_solution = True
    if first_solutions:
        first_sol = first_solutions[0]
        for sol in first_solutions[1:]:
            if sol != first_sol:
                consistent_first_solution = False
                break
    
    print(f"   - ¿Siempre encuentra la misma primera solución? {consistent_first_solution}")
    print(f"   - ¿El tiempo es consistente entre ejecuciones? {max_time - min_time < 0.001}")
    print(f"   - ¿Los nodos explorados son consistentes? {all(x == nodes_explored_list[0] for x in nodes_explored_list)}")
    
    # Mostrar detalles adicionales
    print(f"\n5. DETALLES ADICIONALES:")
    print(f"   - Tiempos individuales: {[f'{t:.6f}' for t in execution_times]}")
    print(f"   - Nodos explorados: {nodes_explored_list}")
    print(f"   - Soluciones por ejecución: {solutions_found}")


def test_first_solution_consistency(n: int, num_tests: int = 5):
    """
    Prueba adicional: verifica si siempre encuentra exactamente la misma primera solución.
    """
    print(f"\n=== PRUEBA ADICIONAL: Consistencia de Primera Solución ({num_tests} pruebas) ===")
    
    first_solutions_test = []
    nodes_test = []
    
    for test in range(num_tests):
        solution = []
        board = [[0 for i in range(n)] for j in range(n)]
        nodes_counter = [0]
        solve(board, 0, track_solutions=True, nodes_counter=nodes_counter)
        
        if solution:
            first_solutions_test.append(copy.deepcopy(solution[0]))
            nodes_test.append(nodes_counter[0])
    
    # Comparar todas las primeras soluciones
    all_equal = True
    if first_solutions_test:
        reference = first_solutions_test[0]
        for i, sol in enumerate(first_solutions_test[1:], 1):
            if sol != reference:
                all_equal = False
                print(f"   Diferencia encontrada en prueba {i+1}")
                break
    
    print(f"   - ¿Todas las primeras soluciones son idénticas? {all_equal}")
    print(f"   - ¿Nodos explorados consistentes? {all(x == nodes_test[0] for x in nodes_test)}")
    
    if all_equal and first_solutions_test:
        print("   Primera solución consistente:")
        printboard(first_solutions_test[0])


# Función para mostrar tabla de resultados como en tu imagen
def print_results_table():
    """
    Muestra los resultados en formato de tabla similar a tu imagen.
    """
    print("\n" + "="*60)
    print("TABLA DE RESULTADOS - BACKTRACKING")
    print("="*60)
    print(f"{'Ejecución':<12} {'Tiempo (s)':<12} {'Nodos':<12} {'Soluciones':<12}")
    print("-"*60)
    
    for i in range(len(execution_times)):
        time_str = f"{execution_times[i]:.6f}"
        nodes_str = f"{nodes_explored_list[i]}"
        sol_str = f"{solutions_found[i]}"
        print(f"{i+1:<12} {time_str:<12} {nodes_str:<12} {sol_str:<12}")
    
    print("-"*60)
    print(f"{'PROMEDIO':<12} {sum(execution_times)/len(execution_times):.6f}  {sum(nodes_explored_list)/len(nodes_explored_list):<10.0f}  {sum(solutions_found)/len(solutions_found):<10.0f}")


# Ejecutar el experimento
if __name__ == "__main__":
    n = 8
    num_executions = 10
    
    # Experimento principal
    run_experiment(n, num_executions)
    
    # Mostrar tabla de resultados
    print_results_table()
    
    # Prueba adicional de consistencia de primera solución
    test_first_solution_consistency(n, 5)