# Vertex Cover


Implementação do problema **Vertex Cover** em Python, sem dependências externas.

## Alunos
Pâmela Baron, Dereck Conink, Andressa Lopes

---

## Problema

Dado um grafo, o objetivo é encontrar o menor conjunto de vértices capaz de 
“cobrir” todas as arestas, ou seja, toda aresta deve tocar pelo menos um vértice 
escolhido. Pode representar monitoramento de redes, segurança e cobertura de 
conexões. 
---

## Estrutura do Projeto

```
vertex_cover.py   <- código-fonte principal
readme.md         
```

---

## Pré-requisitos

Apenas **Python 3.7 ou superior**. 

---

## Como Executar

### 1. Clone ou baixe o arquivo

### 2. Execute

```bash
python vertex_cover.py
```

---

## Saída Esperada

O programa executa dois exemplos automaticamente ao rodar:

**Exemplo 1 Grafo Simples:**

```
  Vértices : [1, 2, 3, 4]
  Arestas  : [(1, 2), (2, 3), (2, 4)]

  [Força Bruta (Exato)]
  Cobertura encontrada : [2]
  Tamanho              : 1 vértice(s)
  Status               : VÁLIDA

  [Aproximação 2x]
  Cobertura encontrada : [2, 3]
  Tamanho              : 2 vértice(s)
  Status               : VÁLIDA
```

**Exemplo 2 Rede de Câmeras - grafo de 6 vértices:**

```
  Vértices : ['A', 'B', 'C', 'D', 'E', 'F']
  Arestas  : [('A','B'), ('A','D'), ('B','C'), ('B','E'), ('C','F'), ('D','E'), ('E','F')]

  [Força Bruta (Exato)]
  Cobertura encontrada : ['A', 'C', 'E']
  Tamanho              : 3 vértice(s)
  Status               : VÁLIDA
```

---

## Como Criar seu Próprio Grafo

Edite a seção `if __name__ == "__main__":` no final do arquivo:

```python
# Defina seus próprios vértices e arestas
meus_vertices = ["X", "Y", "Z", "W"]
minhas_arestas = [("X", "Y"), ("Y", "Z"), ("Z", "W"), ("X", "W")]

# Exiba o grafo
exibir_grafo(meus_vertices, minhas_arestas)

# Execute a força bruta (recomendado somente para até ~20 vértices)
resultado = vertex_cover_forca_bruta(meus_vertices, minhas_arestas)
exibir_resultado("Força Bruta", resultado, minhas_arestas)

# Execute a aproximação (funciona para grafos grandes)
resultado_aprox = vertex_cover_aproximacao(meus_vertices, minhas_arestas)
exibir_resultado("Aproximação 2x", resultado_aprox, minhas_arestas)
```

---

## Algoritmos Implementados

| Algoritmo | Complexidade | Garante ótimo? | Indicado para |
|---|---|---|---|
| Força Bruta | O(2ⁿ × m) |  Sim | Grafos pequenos (≤ 20 vértices) |
| Aproximação 2x | O(n + m) |  Não (≤ 2× ótimo) | Grafos grandes |

---

## Aviso de Desempenho

A força bruta avalia **2ⁿ subconjuntos**. Para grafos com muitos vértices, o tempo de execução cresce exponencialmente:

| Vértices | Subconjuntos avaliados |
|---|---|
| 10 | 1.024 |
| 20 | 1.048.576 |
| 30 | ~1 bilhão |
| 50 | inviável |

Para grafos grandes, use somente o algoritmo de **aproximação**.
