# projeto2-SO

Projeto de Algoritmos de Substituicao de Pagina da disciplina de Sistemas Operacionais I (UFPB, 2026.2).

O programa le o numero de quadros da memoria e uma sequencia de referencias a paginas, e imprime quantas faltas de pagina acontecem com os algoritmos FIFO, OTM (otimo) e LRU.

## Contexto

Com memoria virtual, cada processo enxerga um espaco de enderecos que pode ser maior que a RAM disponivel. Esse espaco e dividido em paginas, e a RAM e dividida em quadros do mesmo tamanho. So uma parte das paginas fica na RAM ao mesmo tempo; o resto fica no disco.

Quando o processo acessa uma pagina que nao esta na RAM, acontece uma falta de pagina, e o sistema operacional precisa trazer essa pagina do disco. Isso e muito mais lento que um acesso a memoria. Se todos os quadros estao ocupados, o SO tem que escolher uma pagina para sair. Essa escolha e o algoritmo de substituicao de pagina, e ela muda bastante o numero de faltas.

A ideia do projeto e comparar na pratica os algoritmos vistos em aula, rodando os tres com a mesma sequencia de referencias e contando as faltas de cada um.

## Os algoritmos

Nos tres, a primeira vez que cada pagina e carregada tambem conta como falta.

- FIFO: sai a pagina que entrou na memoria primeiro. E o mais simples, mas nao leva em conta se a pagina ainda esta sendo usada. Sofre da anomalia de Belady: com mais quadros, o numero de faltas pode aumentar. A sequencia de `casos/1.in` da 10 faltas com 4 quadros e 9 com 3.
- OTM (otimo): sai a pagina que vai demorar mais para ser usada de novo (ou que nao vai ser usada nunca mais). Da o menor numero de faltas possivel, mas precisa saber as referencias futuras, entao nao da para usar num SO de verdade. Serve de referencia para avaliar os outros.
- LRU: sai a pagina que esta ha mais tempo sem ser usada. Usa o passado recente como palpite para o futuro e costuma ficar perto do otimo. Num SO de verdade, precisa de ajuda do hardware para saber quando cada pagina foi usada.

## Entrada e saida

A entrada tem um numero inteiro por linha. O primeiro e a quantidade de quadros da RAM, e os outros sao as referencias as paginas, na ordem em que acontecem.

```
4
1
2
3
4
1
2
5
1
2
3
4
5
```

A saida tem uma linha por algoritmo, com a sigla e o numero de faltas:

```
FIFO 10
OTM 6
LRU 8
```

## Como rodar

Precisa de Python 3.8 ou mais novo. Nao usa nenhuma biblioteca externa.

```
python3 main.py entrada.txt
```

Tambem da pra mandar a entrada pelo terminal:

```
python3 main.py < entrada.txt
```

## Testes

```
python3 -m unittest
```

## Organizacao

- `main.py`: programa principal (le a entrada, roda os algoritmos e imprime a saida)
- `algoritmos.py`: FIFO, OTM e LRU
- `tests/`: testes
- `casos/`: entradas e saidas esperadas usadas no teste de ponta a ponta (os exemplos do enunciado)

## Combinado entre as funcoes

- `ler_entrada(texto)` devolve `(quadros, referencias)`, com as referencias na ordem do arquivo
- `fifo`, `otm` e `lru` recebem `(quadros, referencias)` e devolvem o numero de faltas de pagina
- Nenhum algoritmo muda a lista de referencias recebida

## Dupla

- Marco Antonio de Vasconcelos Souza Filho
- Eliabe Rodrigues Pereira
