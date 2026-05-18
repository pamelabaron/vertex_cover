from itertools import combinations

# Representação do grafo

def criar_grafo(vertices, arestas):
    grafo = {v: [] for v in vertices}
    for u, v in arestas:
        grafo[u].append(v)
        grafo[v].append(u)
    return grafo

# Verificação se um conjunto cobre todas as arestas

def e_cobertura_valida(arestas, conjunto_vertices):
    for u, v in arestas:
        if u not in conjunto_vertices and v not in conjunto_vertices:
            return False  # aresta descoberta encontrada
    return True


# Algoritmo Exato - Força Bruta (O(2^n))

def vertex_cover_forca_bruta(vertices, arestas):
    n = len(vertices)
    # Testa subconjuntos de tamanho crescente (0, 1, 2, ..., n)
    for tamanho in range(n + 1):
        for subconjunto in combinations(vertices, tamanho):
            candidato = set(subconjunto)
            if e_cobertura_valida(arestas, candidato):
                return candidato  # primeiro (menor) conjunto válido encontrado

    return set(vertices)  # caso extremo: retorna todos os vértices

# Algoritmo de Aproximação 2x (heurística gulosa)

def vertex_cover_aproximacao(vertices, arestas):
    arestas_restantes = set(arestas)  # cópia das arestas para manipulação
    cobertura = set()

    while arestas_restantes:
        # Pega qualquer aresta não coberta
        u, v = next(iter(arestas_restantes))

        # Adiciona os dois extremos ao conjunto de cobertura
        cobertura.add(u)
        cobertura.add(v)

        # Remove todas as arestas que já estão cobertas por u ou v
        arestas_restantes = {
            (a, b) for (a, b) in arestas_restantes
            if a not in cobertura and b not in cobertura
        }

    return cobertura

# Exibição dos resultados

def exibir_grafo(vertices, arestas):
    # Imprime as informações do grafo de forma legível.
    print("=" * 50)
    print("  GRAFO DE ENTRADA")
    print("=" * 50)
    print(f"  Vértices : {sorted(vertices)}")
    print(f"  Arestas  : {sorted(arestas)}")
    print(f"  Total de vértices : {len(vertices)}")
    print(f"  Total de arestas  : {len(arestas)}")
    print()


def exibir_resultado(nome_algoritmo, cobertura, arestas):
    #Imprime o resultado de um algoritmo, com validação
    valido = e_cobertura_valida(arestas, cobertura)
    status = "VÁLIDA" if valido else "INVÁLIDA"
    print(f"  [{nome_algoritmo}]")
    print(f"  Cobertura encontrada : {sorted(cobertura)}")
    print(f"  Tamanho              : {len(cobertura)} vértice(s)")
    print(f"  Status               : {status}")
    print()


# Programa principal

if __name__ == "__main__":

    print('-' * 50 + "\n")
    print("  EXEMPLO 1 Grafo Simples")
    print('-' * 50 + "\n")

    vertices_ex1 = [1, 2, 3, 4]
    arestas_ex1 = [(1, 2), (2, 3), (2, 4)]

    exibir_grafo(vertices_ex1, arestas_ex1)

    # Força bruta — garantido encontrar o mínimo
    cobertura_exata = vertex_cover_forca_bruta(vertices_ex1, arestas_ex1)
    exibir_resultado("Força Bruta (Exato)", cobertura_exata, arestas_ex1)

    # Aproximação — rápida, mas pode ser maior que o mínimo
    cobertura_aprox = vertex_cover_aproximacao(vertices_ex1, arestas_ex1)
    exibir_resultado("Aproximação 2x", cobertura_aprox, arestas_ex1)

    print('-' * 50 + "\n")
    print("  EXEMPLO 2 Rede de Câmeras de Segurança")
    print('-' * 50 + "\n")

    vertices_ex2 = ["A", "B", "C", "D", "E", "F"]
    arestas_ex2 = [
        ("A", "B"), ("B", "C"),
        ("A", "D"), ("B", "E"), ("C", "F"),
        ("D", "E"), ("E", "F"),
    ]

    exibir_grafo(vertices_ex2, arestas_ex2)

    cobertura_exata2 = vertex_cover_forca_bruta(vertices_ex2, arestas_ex2)
    exibir_resultado("Força Bruta (Exato)", cobertura_exata2, arestas_ex2)

    cobertura_aprox2 = vertex_cover_aproximacao(vertices_ex2, arestas_ex2)
    exibir_resultado("Aproximação 2x", cobertura_aprox2, arestas_ex2)

    #  Conclusão 
    print("=" * 50)
    print("  OBSERVAÇÃO SOBRE COMPLEXIDADE")
    print("=" * 50)
    print("  A força bruta testa 2^n subconjuntos.")
    print("  Para n = 10 -> 1.024 subconjuntos")
    print("  Para n = 20 -> 1.048.576 subconjuntos")
    print("  Para n = 50 ->inviável computacionalmente")
    print()
    print("  A aproximação 2x resolve em tempo O(n + m),")
    print("  mas pode usar até 2x mais vértices que o ótimo.")
    print("=" * 50 + "\n")