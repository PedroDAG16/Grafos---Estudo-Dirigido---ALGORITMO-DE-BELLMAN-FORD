# Estudo Dirigido 2 — Algoritmo de Bellman-Ford

Este documento reúne a resolução de todas as questões obrigatórias do Estudo Dirigido sobre o algoritmo **Bellman-Ford**.

---

## 1. Arquitetura e Execução do Projeto

O projeto foi organizado em módulos independentes dentro do pacote `src/` e integrado pelo ponto de entrada `main.py`, utilizando exclusivamente recursos nativos do Python 3 sem dependência de bibliotecas externas de grafos. Essa separação isola a modelagem do dígrafo, a lógica de relaxamento iterativo e a reconstrução de caminhos, facilitando a leitura e a execução dos casos de teste.

A estrutura de diretórios do projeto `estudo_dirigido_bellman_ford/` organiza-se da seguinte forma:

* **`src/`** — Pacote contendo os módulos principais do algoritmo:
  * **`__init__.py`** — Inicializador do pacote Python.
  * **`grafo.py`** — Parte I: criação da lista de adjacência direcionada.
  * **`bellman_ford.py`** — Parte II: algoritmo de Bellman-Ford e detecção de ciclo negativo.
  * **`caminho.py`** — Parte IV: reconstrução e formatação da rota mínima.
* **`main.py`** — Partes III, V e VI: execução principal e testes de validação.

Para executar o projeto completo e visualizar todas as saídas no terminal, basta abrir o terminal na pasta raiz `estudo_dirigido_bellman_ford/` e rodar o comando `python main.py` (ou `python3 main.py`).

---

## 2. Parte I — Criação do Grafo Direcionado Ponderado (Questões 1 a 4)

A modelagem computacional parte do grafo-base direcionado e ponderado da Figura 1 do roteiro, composto pelos vértices `['A', 'B', 'C', 'D', 'E', 'F']` e por nove arcos orientados. A ordem exata de registro das arestas é determinante para o acompanhamento manual, pois as atualizações propagam-se dentro da mesma passada.

### Questão 1 — Registro das nove arestas em tuplas

As nove ligações direcionadas da Figura 1 são registradas em Python como uma lista de tuplas no formato `(origem, destino, peso)`, preservando a sequência de referência do estudo dirigido:

```python
vertices = ['A', 'B', 'C', 'D', 'E', 'F']
arestas = [
    ('A', 'B', 4), ('A', 'C', 2), ('C', 'B', -1),
    ('B', 'D', 2), ('C', 'D', 5), ('D', 'E', -2),
    ('E', 'F', 3), ('B', 'F', 10), ('C', 'E', 7)
]
```

### Questão 2 — Implementação de `criar_grafo` e exibição das listas (`src/grafo.py`)

A função `criar_grafo(vertices, arestas)` constrói um dicionário de listas de adjacência em que cada vértice é inicializado mesmo que não possua arcos de saída, como ocorre com o vértice `F`. Em seguida, cada tupla `(u, v, peso)` é inserida apenas na lista do vértice de origem `u`.

```python
def criar_grafo(vertices, arestas):
    """
    [PARTE I - CRIAÇÃO DO GRAFO DIRECIONADO PONDERADO]
    Representa um grafo direcionado por lista de adjacência.
    """
    # PASSO 1 – INICIALIZAR AS LISTAS
    lista = {}
    for v in vertices:
        lista[v] = []  # Todos os vértices devem existir

    # PASSO 2 – REGISTRAR ARCOS COM PESOS
    for u, v, peso in arestas:
        lista[u].append((v, peso))  # Apenas u -> v (grafo direcionado)

    return lista
```

A execução da função sobre o grafo-base produz as seguintes listas de adjacência de `A` até `F`:

* **A**: `[('B', 4), ('C', 2)]`
* **B**: `[('D', 2), ('F', 10)]`
* **C**: `[('B', -1), ('D', 5), ('E', 7)]`
* **D**: `[('E', -2)]`
* **E**: `[('F', 3)]`
* **F**: `[]`

### Questão 3 — Por que não inserir automaticamente a ligação de retorno?

Em um grafo direcionado (dígrafo), as conexões são assimétricas e possuem sentido único definido de `u` para `v`. Inserir automaticamente a tupla `(u, peso)` na lista de adjacência de `v` transformaria o modelo em um grafo não direcionado, permitindo transitar no sentido inverso inexistente (como ir de `B` para `A` ou de `F` para `E`) e invalidando completamente os custos e a existência de rotas no problema.

### Questão 4 — Arestas com pesos negativos e seu significado

O grafo-base contém duas arestas com pesos negativos: **`C -> B` com peso `-1`** e **`D -> E` com peso `-2`**. Em problemas modelados por grafos ponderados, pesos negativos representam reduções de custo, ganhos, créditos, reembolsos ou bônus obtidos ao percorrer determinada transição. Na otimização de rotas, eles fazem com que um caminho mais longo em quantidade de saltos possa resultar em um custo acumulado menor do que conexões diretas mais curtas.

---

## 3. Parte II — Pseudocódigo Comentado de Bellman-Ford em Python (Questões 5 a 9)

A tradução do algoritmo preserva fielmente os nomes das estruturas de controle (`distancia`, `anterior`, `mudou`) e a lógica dos quatro passos do pseudocódigo: inicialização, laço de até $|V| - 1$ passadas com parada antecipada, detecção de ciclo negativo alcançável e retorno dos resultados.

A tabela a seguir sintetiza a correspondência direta entre os elementos do pseudocódigo e os recursos nativos de Python adotados no módulo `src/bellman_ford.py`.

| Linguagem Algorítmica | Recurso em Python | Finalidade no Algoritmo |
| :--- | :--- | :--- |
| `infinito` | `float("inf")` | Representar distância inicial desconhecida ou inalcançável |
| `NULO` | `None` | Indicar ausência de predecessor registrado |
| `falso` / `verdadeiro` | `False` / `True` | Controlar a flag `mudou` e o retorno de ciclo negativo |
| `Para i de 1 até \|V\|-1` | `for i in range(1, len(vertices)):` | Executar no máximo $|V| - 1$ passadas completas |
| `Para cada (u, v, peso) em arestas` | `for u, v, peso in arestas:` | Varrer todas as arestas para tentativa de relaxamento |
| `Interromper` | `break` | Encerrar antecipadamente quando nenhuma distância melhorar |
| `E` / `≠` | `and` / `!=` | Garantir que `u` seja alcançável antes de testar `u -> v` |

### Implementação de `bellman_ford` (`src/bellman_ford.py`)

O código abaixo atende às questões 5 a 9, inicializando os dicionários, garantindo que `candidato = distancia[u] + peso` seja calculado apenas quando `distancia[u] != float("inf")`, aplicando atualização estrita (`<`), registrando o estado de cada passada e executando a passada adicional para detectar ciclos negativos alcançáveis.

```python
def bellman_ford(vertices, arestas, origem, verbose=True):
    """
    [PARTE II - ALGORITMO DE BELLMAN-FORD]
    Calcula menores caminhos a partir de 'origem' em grafo direcionado com pesos negativos
    e detecta ciclos negativos alcançáveis a partir da origem.
    """
    # PASSO 1 – INICIALIZAR DISTÂNCIAS E PREDECESSORES
    distancia = {}
    anterior = {}

    for v in vertices:
        distancia[v] = float("inf")  # Ainda não há rota conhecida
        anterior[v] = None           # Nenhum predecessor registrado

    distancia[origem] = 0            # Custo da origem para ela mesma

    # PASSO 2 – REPETIR ATÉ |V|-1 PASSADAS
    for i in range(1, len(vertices)):
        mudou = False  # Detecta se houve melhoria na passada

        for u, v, peso in arestas:
            # Calcula candidato apenas quando u for alcançável
            if distancia[u] != float("inf"):
                candidato = distancia[u] + peso
                if candidato < distancia[v]:
                    distancia[v] = candidato  # Relaxamento da aresta u -> v
                    anterior[v] = u           # Salvar predecessor
                    mudou = True

        if verbose:
            print(f"Passada {i}:")
            print("  distancia:", distancia)
            print("  anterior: ", anterior)

        if not mudou:
            # Nenhuma melhora: pode encerrar antecipadamente
            break

    # PASSO 3 – TESTAR CICLO NEGATIVO ALCANÇÁVEL
    for u, v, peso in arestas:
        if distancia[u] != float("inf") and distancia[u] + peso < distancia[v]:
            # Ainda é possível melhorar: existe ciclo negativo alcançável
            return distancia, anterior, True

    # PASSO 4 – DEVOLVER RESULTADOS
    return distancia, anterior, False
```

---

## 4. Parte III — Acompanhamento Manual e Tabela de Passadas (Questões 10 a 12)

O rastreamento manual parte do estado inicial `A = 0` e `B = C = D = E = F = ∞`, percorrendo as nove arestas na ordem exata da Figura 1: `A->B`, `A->C`, `C->B`, `B->D`, `C->D`, `D->E`, `E->F`, `B->F`, `C->E`.

Na **Passada 1**, as atualizações ocorrem imediatamente e propagam melhorias dentro da própria rodada:
1. **`A -> B (4)`**: `0 + 4 = 4 < ∞`, atualiza `d(B) = 4` e `ant(B) = A`.
2. **`A -> C (2)`**: `0 + 2 = 2 < ∞`, atualiza `d(C) = 2` e `ant(C) = A`.
3. **`C -> B (-1)`**: `2 + (-1) = 1 < 4`, melhora `d(B) = 1` e `ant(B) = C`.
4. **`B -> D (2)`**: `1 + 2 = 3 < ∞`, atualiza `d(D) = 3` e `ant(D) = B`.
5. **`C -> D (5)`**: `2 + 5 = 7`, não melhora pois `7 >= 3`.
6. **`D -> E (-2)`**: `3 + (-2) = 1 < ∞`, atualiza `d(E) = 1` e `ant(E) = D`.
7. **`E -> F (3)`**: `1 + 3 = 4 < ∞`, atualiza `d(F) = 4` e `ant(F) = E`.
8. **`B -> F (10)`**: `1 + 10 = 11`, não melhora pois `11 >= 4`.
9. **`C -> E (7)`**: `2 + 7 = 9`, não melhora pois `9 >= 1`.

Na **Passada 2**, todas as nove arestas são testadas novamente com esses valores e nenhuma reduz qualquer distância (`mudou = False`), acionando o encerramento antecipado sem necessidade das passadas 3, 4 e 5.

A tabela abaixo apresenta a evolução das distâncias ao longo das etapas, indicando os valores obtidos até a parada antecipada na Passada 2 e a estabilização mantida até o limite de $|V| - 1 = 5$ passadas.

| Etapa | `d(A)` | `d(B)` | `d(C)` | `d(D)` | `d(E)` | `d(F)` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Inicial** | `0` | `∞` | `∞` | `∞` | `∞` | `∞` |
| **Passada 1** | `0` | `1` | `2` | `3` | `1` | `4` |
| **Passada 2** | `0` | `1` | `2` | `3` | `1` | `4` |
| **Passada 3** *(não executada por parada antecipada)* | `0` | `1` | `2` | `3` | `1` | `4` |
| **Passada 4** *(não executada por parada antecipada)* | `0` | `1` | `2` | `3` | `1` | `4` |
| **Passada 5** *(não executada por parada antecipada)* | `0` | `1` | `2` | `3` | `1` | `4` |

O quadro complementar de predecessores confirma que a cadeia final já se consolida integralmente ao término da primeira passada.

| Momento | `ant(B)` | `ant(C)` | `ant(D)` | `ant(E)` | `ant(F)` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Inicial** | `–` | `–` | `–` | `–` | `–` |
| **Após 1ª passada** | `C` | `A` | `B` | `D` | `E` |
| **Final** | `C` | `A` | `B` | `D` | `E` |

### Questão 10 — Como a aresta `C -> B (-1)` modifica o custo atribuído a `B`?

No início da primeira passada, a aresta `A -> B (4)` define provisoriamente `d(B) = 4` com predecessor `A`. Logo em seguida, `A -> C (2)` estabelece `d(C) = 2`. Como `C -> B (-1)` aparece depois na lista de arestas, o algoritmo avalia `distancia['C'] + (-1) = 2 - 1 = 1`. Como `1 < 4`, ocorre o relaxamento: `d(B)` cai de `4` para `1` e `ant(B)` é atualizado para `'C'`.

### Questão 11 — Em qual passada o algoritmo deixa de melhorar as distâncias?

O algoritmo deixa de melhorar as distâncias na **Passada 2**. Como a ordem das arestas da Figura 1 segue naturalmente o fluxo topológico do caminho ótimo (`A -> C -> B -> D -> E -> F`), todas as melhorias já se propagam durante a Passada 1. Na Passada 2, nenhum relaxamento é bem-sucedido e a flag `mudou` permanece `False`.

### Questão 12 — Por que é possível encerrar antes de completar as cinco passadas?

O algoritmo de Bellman-Ford é determinístico e cada passada avalia exatamente o mesmo conjunto de arestas. Se uma passada inteira termina com `mudou = False`, significa que nenhuma distância foi reduzida; portanto, todas as passadas subsequentes analisariam exatamente os mesmos valores de `distancia` e também não produziriam melhorias, tornando seguro interromper o laço com `break`.

---

## 5. Parte IV — Reconstrução do Caminho Mínimo (Questões 13 a 16)

A reconstrução transforma o dicionário `anterior` em uma rota ordenada da origem até o destino. A verificação prévia de alcançabilidade impede laços inválidos ou rotas falsas quando `distancia[destino] == float("inf")`, e a execução principal só reconstrói rotas quando não há ciclo negativo alcançável.

### Questão 13 — Implementação de `reconstruir_caminho` (`src/caminho.py`)

O módulo `src/caminho.py` percorre os predecessores do destino até a origem utilizando `append()` e inverte a lista resultante com `reverse()`.

```python
def reconstruir_caminho(anterior, origem, destino, distancia):
    """
    [PARTE IV - RECONSTRUÇÃO DO CAMINHO MÍNIMO]
    Transforma o vetor de predecessores em uma rota da origem até o destino.
    """
    # PASSO 1 – VERIFICAR SE O DESTINO É ALCANÇÁVEL
    if distancia[destino] == float("inf"):
        return []  # Não existe caminho desde a origem

    # PASSO 2 – PERCORRER OS PREDECESSORES DE TRÁS PARA FRENTE
    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        if atual == origem:
            break
        atual = anterior[atual]

    caminho.reverse()

    # PASSO 3 – ENTREGAR A ROTA DA ORIGEM AO DESTINO
    if not caminho or caminho[0] != origem:
        return []
    return caminho


def formatar_rota(caminho):
    """Formata a lista de vértices no padrão 'A -> ... -> F'."""
    if not caminho:
        return "Sem caminho"
    return " -> ".join(caminho)
```

### Questões 14 e 15 — Rota de `A` até `F` e testes para `B`, `D` e `E`

Executando `reconstruir_caminho` sobre o grafo-base a partir da origem `A`, obtêm-se as seguintes rotas e custos mínimos:

* **`A -> F`**: rota **`A -> C -> B -> D -> E -> F`** | custo mínimo = **`4`** (soma: $2 + (-1) + 2 + (-2) + 3 = 4$).
* **`A -> B`**: rota **`A -> C -> B`** | custo mínimo = **`1`**.
* **`A -> D`**: rota **`A -> C -> B -> D`** | custo mínimo = **`3`**.
* **`A -> E`**: rota **`A -> C -> B -> D -> E`** | custo mínimo = **`1`**.

### Questão 16 — Por que o número de arestas de uma rota não determina seu custo?

Em grafos ponderados, o custo total de um percurso é a soma dos pesos de suas arestas, e não a quantidade de saltos realizados. No grafo-base, o caminho `A -> B -> F` utiliza apenas **2 arestas**, mas acumula custo $4 + 10 = 14$. Já a rota ótima `A -> C -> B -> D -> E -> F` percorre **5 arestas**, porém soma apenas **4** porque aproveita os pesos negativos de `C -> B (-1)` e `D -> E (-2)` para reduzir drasticamente o custo total.

---

## 6. Parte V — Integração Modular do Programa (`main.py`)

O arquivo `main.py` unifica os módulos de criação do dígrafo, execução do algoritmo de Bellman-Ford e reconstrução de caminhos, além de isolar os seis cenários de teste em cópias das listas originais para não corromper o grafo-base.

```python
from src.grafo import criar_grafo
from src.bellman_ford import bellman_ford
from src.caminho import reconstruir_caminho, formatar_rota


def main():
    vertices = ['A', 'B', 'C', 'D', 'E', 'F']
    arestas = [
        ('A', 'B', 4), ('A', 'C', 2), ('C', 'B', -1),
        ('B', 'D', 2), ('C', 'D', 5), ('D', 'E', -2),
        ('E', 'F', 3), ('B', 'F', 10), ('C', 'E', 7)
    ]

    # --- PARTE I: LISTA DE ADJACÊNCIA (GRAFO DIRECIONADO) ---
    print("=== PARTE I: LISTA DE ADJACÊNCIA (DIRECIONADO) ===")
    grafo = criar_grafo(vertices, arestas)
    for v in vertices:
        print(f"{v}: {grafo[v]}")

    # --- PARTES II & III: EXECUÇÃO PASSO A PASSO ---
    print("\n=== PARTES II & III: EXECUÇÃO DE BELLMAN-FORD (ORIGEM A) ===")
    distancia, anterior, tem_ciclo = bellman_ford(vertices, arestas, 'A', verbose=True)
    print(f"Ciclo negativo alcançável? {tem_ciclo}")

    # --- PARTE IV: RECONSTRUÇÃO DE CAMINHOS ---
    print("\n=== PARTE IV: RECONSTRUÇÃO DE CAMINHOS (ORIGEM A) ===")
    if not tem_ciclo:
        for destino in ['F', 'B', 'D', 'E']:
            rota = reconstruir_caminho(anterior, 'A', destino, distancia)
            print(f"A -> {destino}: rota = {formatar_rota(rota)} | custo = {distancia[destino]}")

    # --- PARTE VI: BATERIA DE TESTES DE VALIDAÇÃO ---
    print("\n=== PARTE VI: TESTES DE VALIDAÇÃO ===")

    # Teste 1: Original; A -> F
    r1 = reconstruir_caminho(anterior, 'A', 'F', distancia)
    print(f"Teste 1 (Original A -> F): rota={r1}, custo={distancia['F']}, ciclo={tem_ciclo}")

    # Teste 2: Original; A -> A
    r2 = reconstruir_caminho(anterior, 'A', 'A', distancia)
    print(f"Teste 2 (Original A -> A): rota={r2}, custo={distancia['A']}")

    # Teste 3: Original; A -> D
    r3 = reconstruir_caminho(anterior, 'A', 'D', distancia)
    print(f"Teste 3 (Original A -> D): rota={r3}, custo={distancia['D']}, anterior[D]={anterior['D']}")

    # Teste 4: Adicionar G isolado; A -> G
    vertices_t4 = vertices + ['G']
    d4, a4, c4 = bellman_ford(vertices_t4, arestas, 'A', verbose=False)
    r4 = reconstruir_caminho(a4, 'A', 'G', d4)
    print(f"Teste 4 (G isolado A -> G): rota={r4}, custo={d4['G']}, ciclo={c4}")

    # Teste 5: Adicionar E -> B com peso -5 (ciclo negativo alcançável)
    arestas_t5 = arestas + [('E', 'B', -5)]
    d5, a5, c5 = bellman_ford(vertices, arestas_t5, 'A', verbose=False)
    print(f"Teste 5 (E -> B peso -5): ciclo negativo alcançável detectado = {c5}")

    # Teste 6: Adicionar G -> G com peso -1, G isolado (ciclo inalcançável desde A)
    vertices_t6 = vertices + ['G']
    arestas_t6 = arestas + [('G', 'G', -1)]
    d6, a6, c6 = bellman_ford(vertices_t6, arestas_t6, 'A', verbose=False)
    print(f"Teste 6 (G -> G peso -1, G isolado): ciclo negativo alcançável desde A = {c6}")


if __name__ == "__main__":
    main()
```

---

## 7. Parte VI — Testes de Validação e Análise Teórica (Questões 17 a 20)

A bateria de testes valida o comportamento do algoritmo em cenários normais, casos de borda com vértices isolados e cenários críticos envolvendo ciclos de peso negativo alcançáveis e inalcançáveis a partir da origem.

### Questão 17 — Saída do programa e estado das passadas nos 6 testes

A tabela abaixo resume os resultados obtidos na execução dos seis testes obrigatórios do roteiro.

| Teste | Configuração / Consulta | Resultado Observado | Verificação |
| :---: | :--- | :--- | :--- |
| **1** | Grafo original; `A -> F` | Rota `['A', 'C', 'B', 'D', 'E', 'F']`, custo `4`, ciclo `False` | Custo mínimo exato e rota válida |
| **2** | Grafo original; `A -> A` | Rota `['A']`, custo `0` | Caso trivial da origem |
| **3** | Grafo original; `A -> D` | Rota `['A', 'C', 'B', 'D']`, custo `3`, `anterior['D'] = 'B'` | Predecessores consistentes |
| **4** | Adicionar `G` isolado; `A -> G` | Rota `[]`, custo `inf`, ciclo `False` | Tratamento correto de vértice inalcançável |
| **5** | Adicionar `E -> B` com peso `-5` | Ciclo negativo alcançável detectado: `True` | Detecta o ciclo `B -> D -> E -> B` (peso `-5`) |
| **6** | Adicionar `G -> G` (`-1`), `G` isolado | Ciclo negativo alcançável desde `A`: `False` | Não sinaliza ciclo inalcançável (`d(G) == inf`) |

Nos testes 1 a 3 (grafo original), a **Passada 1** estabiliza todas as distâncias (`{'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 1, 'F': 4}`) e a **Passada 2** encerra antecipadamente (`mudou = False`). Nos testes 4 e 6, o comportamento das passadas sobre `A` até `F` é idêntico (convergência na Passada 1 e parada na Passada 2), mantendo `distancia['G'] = float("inf")` e `anterior['G'] = None` em todas as iterações. No **Teste 5**, a inclusão do arco `E -> B (-5)` fecha o ciclo negativo `B -> D -> E -> B` com soma $2 + (-2) + (-5) = -5$, fazendo com que `mudou` permaneça `True` nas 5 passadas completas e acionando o retorno `True` na checagem final.

### Questão 18 — Comparação entre Bellman-Ford e Dijkstra

Embora o algoritmo de Dijkstra seja assintoticamente mais rápido em grafos com pesos não negativos, ele opera de forma gulosa assumindo que, uma vez fechado um vértice de menor distância provisória, nenhum caminho futuro passará a ter custo menor até ele. Portanto, a abordagem de **Bellman-Ford torna-se necessária** sempre que o grafo admitir **arestas com pesos negativos** ou quando for preciso **detectar a existência de ciclos negativos** alcançáveis a partir da origem.

### Questão 19 — Explicação da condição de detecção de ciclo negativo alcançável

Após $|V| - 1$ passadas completas, todo caminho simples ótimo (com no máximo $|V| - 1$ arestas) já deve ter convergido caso não exista ciclo negativo alcançável. Na passada adicional de verificação, o algoritmo testa a condição:

```python
if distancia[u] != float("inf") and distancia[u] + peso < distancia[v]:
```

A primeira cláusula (`distancia[u] != float("inf")`) garante que o vértice `u` seja realmente alcançável a partir da origem `A`, evitando falsos positivos como o do Teste 6 (`G -> G` com peso `-1` isolado). A segunda cláusula (`distancia[u] + peso < distancia[v]`) verifica se ainda é possível reduzir alguma distância após $|V| - 1$ passadas; se isso ocorrer, fica provada a existência de um ciclo de soma negativa acessível desde a origem, no qual o custo pode ser reduzido indefinidamente.

### Questão 20 — Complexidade temporal do algoritmo em função de $|V|$ e $|E|$

A inicialização dos dicionários custa $\mathcal{O}(|V|)$. No passo principal, o laço externo executa no máximo $|V| - 1$ vezes e, a cada iteração, o laço interno percorre todas as $|E|$ arestas do grafo em tempo constante $\mathcal{O}(1)$ por aresta. A verificação final de ciclo negativo percorre novamente as $|E|$ arestas em $\mathcal{O}(|E|)$. Somando os termos, a complexidade temporal de pior caso do algoritmo de Bellman-Ford é expressa por:

$$T(|V|, |E|) = \mathcal{O}(|V|) + \mathcal{O}((|V| - 1) \cdot |E|) + \mathcal{O}(|E|) = \mathcal{O}(|V| \cdot |E|)$$

Quanto ao espaço auxiliar, os dicionários `distancia` e `anterior` ocupam memória linear $\mathcal{O}(|V|)$, além de $\mathcal{O}(|V| + |E|)$ para armazenar a estrutura do grafo.

