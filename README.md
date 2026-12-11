# Lógica de Programação

Este repositório compartilha meus estudos de lógica de programação utilizando Python: desde a instalação da linguagem até estruturas de dados, controle de fluxo, modularização e bibliotecas.

**Material de apoio:** [Ebook - Introdução ao Python - Editora IFRN](https://memoria.ifrn.edu.br/bitstream/handle/1044/2090/EBOOK%20-%20INTRODU%C3%87%C3%83O%20A%20PYTHON%20%28EDITORA%20IFRN%29.pdf?sequence=1&isAllowed=y)

## 📖 Conteúdo completo na Wiki

Todo o conteúdo teórico (instalação, IDEs, variáveis, expressões, controle de fluxo, estruturas de repetição, estruturas de dados, modularização, bibliotecas e glossário) foi organizado em capítulos na **[Wiki deste repositório](../../wiki)**:

1. [Instalação do Python](../../wiki/Instalacao-do-Python)
2. [IDEs e Interpretadores](../../wiki/IDEs-e-Interpretadores)
3. [Variáveis e Atribuição de Valores](../../wiki/Variaveis-e-Atribuicao)
4. [Expressões em Python](../../wiki/Expressoes-em-Python)
5. [Controle de Fluxo](../../wiki/Controle-de-Fluxo)
6. [Estrutura de Repetição - FOR](../../wiki/Estrutura-de-Repeticao-FOR)
7. [Estruturas de Dados](../../wiki/Estruturas-de-Dados)
8. [Listas em Profundidade](../../wiki/Listas-em-Profundidade)
9. [Modularização](../../wiki/Modularizacao)
10. [Bibliotecas](../../wiki/Bibliotecas)
11. [Glossário](../../wiki/Glossario)

## 💻 Exercícios resolvidos (`code-atividades/`)

Resumo do que cada exercício pede e do que dá para aprender em Python ao resolvê-lo. Execute os arquivos como teste para ver cada um funcionando na prática — a maioria pede valores pelo terminal (`input()`). Alguns códigos foram deixados propositalmente incompletos ou com pequenos erros, que fazem parte do aprendizado: identificá-los e corrigi-los é um exercício em si.

### Variáveis, tipos e operadores

| Arquivo | O que pede | O que você aprende |
| --- | --- | --- |
| [ex001.py](code-atividades/ex001.py) | Declarar variáveis de um "personagem" (nome, tipo e xp) e reatribuir o valor de xp. | Declaração e atribuição de variáveis, reatribuição de valores, tipos `str` e `int`. |
| [ex002.py](code-atividades/ex002.py) | Somar dois números e exibir o tipo de diferentes variáveis. | Operador `+`, função `type()`, diferença entre `int`, `float` e `str`. |
| [ex003.py](code-atividades/ex003.py) | Calcular antecessor, sucessor, dobro, triplo, raiz quadrada e média de números lidos do usuário. | `input()` com conversão (`int`), módulo `math`, f-strings, operadores aritméticos. |
| [ex004.py](code-atividades/ex004.py) | Calcular a média ponderada de 4 notas bimestrais e classificar o aluno (aprovado, recuperação ou reprovado). | Média ponderada, `if/elif`, `round()`, formatação de texto colorido no terminal. |
| [ex005.py](code-atividades/ex005.py) | Imprimir "Olá, Mundo!" com cor de fundo e texto no terminal. | Códigos de escape ANSI para cores no terminal. |
| [ex039.py](code-atividades/ex039.py) | Ler o nome do usuário e exibir uma saudação, além de exibir uma idade armazenada em variável. | `input()`, f-strings para formatar a saída. |

### Estruturas de repetição (`for` / `while`)

| Arquivo | O que pede | O que você aprende |
| --- | --- | --- |
| [ex006.py](code-atividades/ex006.py) | Ler as notas de 8 alunos e calcular a média da turma. | Acúmulo de valores em variável (`soma`), `input()` repetido, `float()`. |
| [ex007.py](code-atividades/ex007.py) | Repetir o exercício anterior usando um laço `for` com `range()`. | Laço `for` com `range()`, acumulador dentro do loop. |
| [ex008.py](code-atividades/ex008.py) | Repetir o mesmo cálculo de média usando um laço `while`. | Laço `while` com contador manual, condição de parada. |
| [ex009.py](code-atividades/ex009.py) | Somar os números ímpares de 1 a 11 usando `while`. | `while`, incremento de passo (`cont += 2`), operador `+=`. |
| [ex010.py](code-atividades/ex010.py) | Inverter os caracteres de uma string. | Iteração `for` sobre string, concatenação, método `.upper()`. |
| [ex011.py](code-atividades/ex011.py) | Gerar todos os confrontos possíveis entre times de uma lista (exceto times contra eles mesmos). | Laços `for` aninhados, comparação `!=`, tuplas/strings imutáveis. |
| [ex012.py](code-atividades/ex012.py) / [ex015.py](code-atividades/ex015.py) | Aplicar repetidamente uma fórmula (`a = a*2 - 3`) três vezes com `while`. | Laço `while` com contador, reatribuição de variável a cada iteração. |
| [ex013.py](code-atividades/ex013.py) | Executar um laço `while` com uma condição que nunca se torna falsa. | Entender condições de parada de um `while` e por que um valor pode nunca mudar dentro do loop. |
| [ex014.py](code-atividades/ex014.py) | Ler um número inteiro maior que 1 e informar se é primo, contando seus divisores. | `while True` + `break` para validar entrada, `for` para contar divisores, operador `%`, expressão condicional (ternária) em f-string. |
| [ex016.py](code-atividades/ex016.py) | Simular um caixa eletrônico: validar valor de saque e cédula, calcular a quantidade de cada cédula usada. | Validação de entrada em loop, lista de valores válidos, algoritmo guloso de troco, divisão inteira (`//`) e módulo (`%`). |

### Estruturas de dados (listas, tuplas, dicionários)

| Arquivo | O que pede | O que você aprende |
| --- | --- | --- |
| [ex017.py](code-atividades/ex017.py) | Manipular uma lista: substituir, adicionar, ordenar, inserir e remover elementos. | Métodos de lista: `append()`, `sort()`, `insert()`, `remove()`, `len()`, diferença entre lista e tupla. |
| [ex018.py](code-atividades/ex018.py) | Montar uma lista e exibir cada valor junto com sua posição. | Função `enumerate()` para percorrer índice e valor ao mesmo tempo. |
| [ex019.py](code-atividades/ex019.py) | Ler 5 valores do usuário e armazená-los em uma lista. | `list()`, `range()`, `append()` dentro de um laço, `enumerate()`. |
| [ex20.py](code-atividades/ex20.py) | Copiar uma lista e alterar a cópia sem afetar a original. | Fatiamento (`a[:]`) para copiar listas e evitar referência compartilhada. |
| [ex21.py](code-atividades/ex21.py) | "Achatar" uma lista de listas em uma única lista. | Laços `for` aninhados, listas dentro de listas (*nested lists*). |
| [ex22.py](code-atividades/ex22.py) | Observar o retorno do método `append()`. | Entender que métodos que alteram a lista "in place" (como `append`) retornam `None`. |
| [ex23.py](code-atividades/ex23.py) | Somar os números pares e subtrair os ímpares de uma lista. | `for`, operador `%` para verificar paridade, acumulador com `+=`/`-=`. |
| [ex24.py](code-atividades/ex24.py) | Adicionar um novo item a um dicionário. | Criação de dicionários e inserção de uma nova chave/valor. |
| [ex25.py](code-atividades/ex25.py) | Somar os valores pares e subtrair os ímpares de um dicionário. | Método `.items()` para percorrer chave e valor de um dicionário. |
| [ex26.py](code-atividades/ex26.py) | Extrair uma sublista de uma lista. | Fatiamento de listas (*slicing*) com índices de início e fim. |
| [ex27.py](code-atividades/ex27.py) | Dado o número de um jogador, informar quem veste aquela camisa na seleção. | Tupla de tuplas, desempacotamento de tuplas, validação de intervalo em `while`. |
| [ex28.py](code-atividades/ex28.py) / [ex29.py](code-atividades/ex29.py) | Simular um sistema de caixa de supermercado: cadastrar produtos, excluir itens e exibir o resumo da compra com o total. | Lista de dicionários, `input()` com múltiplos tipos, formatação de texto (`.center()`, `format()`), busca e remoção condicional em lista. |

### Modularização, escopo e funções

| Arquivo | O que pede | O que você aprende |
| --- | --- | --- |
| [ex30.py](code-atividades/ex30.py) | Mostrar que uma variável criada dentro de uma função não existe fora dela. | Escopo local de variáveis. |
| [ex31.py](code-atividades/ex31.py) | Acessar, dentro de uma função, uma variável definida fora dela. | Escopo global e a palavra-chave `global`. |
| [ex32.py](code-atividades/ex32.py) | Criar e chamar uma função simples que imprime uma saudação. | Definição (`def`) e chamada de função. |
| [ex33.py](code-atividades/ex33.py) | Criar uma função que soma dois números e retorna o resultado. | Parâmetros de função e a palavra-chave `return`. |
| [ex34.py](code-atividades/ex34.py) | Mostrar que alterar um número dentro de uma função não altera a variável original. | Passagem de parâmetro por valor (tipos imutáveis). |
| [ex35.py](code-atividades/ex35.py) | Mostrar que alterar uma lista dentro de uma função altera a lista original. | Passagem de parâmetro por referência (tipos mutáveis). |
| [ex41.py](code-atividades/ex41.py) | Criar uma função que recebe dois números e informa qual é o maior (ou se são iguais). | Função com múltiplos parâmetros e `if/elif/else` dentro da função. |
| [ex46.py](code-atividades/ex46.py) | Simular um caixa eletrônico que só aceita notas de 10, 20 e 50 e "imprime" o resultado com pausas. | Função com validação de parâmetro e `return` antecipado, módulo `time` (`time.sleep`), algoritmo de troco com `for`. |
| [ex044.py](code-atividades/ex044.py) | Criar uma função que valida se um número representa um mês (de 1 a 12). | Levantar exceções manualmente com `raise` e `ValueError`. |
| [ex045.py](code-atividades/ex045.py) | Criar uma função dentro de outra função para somar dois valores. | Funções aninhadas (*nested functions*) e closures. |

### Bibliotecas

| Arquivo | O que pede | O que você aprende |
| --- | --- | --- |
| [ex36.py](code-atividades/ex36.py) | Exibir a data de hoje. | Biblioteca padrão `datetime`. |
| [ex37.py](code-atividades/ex37.py) | Fazer uma requisição HTTP e exibir o código de status. | Biblioteca de terceiros `requests`, instalação via `pip`. |
| [ex38.py](code-atividades/ex38.py) | Configurar o empacotamento de uma biblioteca própria. | `setuptools`, arquivo `setup.py`, estrutura básica para publicar um pacote. |
| [ex042.py](code-atividades/ex042.py) / [ex043.py](code-atividades/ex043.py) | Calcular o fatorial de um número informado pelo usuário. | Biblioteca padrão `math` (`math.factorial`). |

### Arquivos e projeto com múltiplos módulos

| Arquivo | O que pede | O que você aprende |
| --- | --- | --- |
| [ex040.py](code-atividades/ex040.py) | Ler o nome do usuário e exibir uma saudação (etapa preparatória para o exercício de leitura de arquivo a seguir). | `input()`, f-strings; serve de base para o exercício seguinte. |
| [041.py](code-atividades/041.py) | Ler e exibir o conteúdo de outro arquivo Python. | Leitura de arquivos com `with open(...)`, gerenciador de contexto. |
| [calcArea.py](code-atividades/calcArea.py) + [main.py](code-atividades/main.py) | Calcular a área de círculo, triângulo ou retângulo a partir de um menu. | Organização do código em múltiplos arquivos/módulos, `import` de módulo próprio, `try/except` para validar entrada, bloco `if __name__ == "__main__"`. |

> O arquivo `ex048.py` ainda está vazio, reservado para um exercício futuro.
