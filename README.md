# Projeto 2 de SO: substituicao de paginas

Simulador dos algoritmos FIFO, OTM (otimo) e LRU, em Python.
Disciplina Sistemas Operacionais I, UFPB, semestre 2026.2.

## Como executar

```
python3 main.py entrada.txt
```

A primeira linha da entrada e o numero de quadros da RAM.
As outras linhas sao as referencias as paginas, uma por linha.

A saida mostra o numero de faltas de pagina de cada algoritmo:

```
FIFO 10
OTM 6
LRU 8
```

## Testes

```
python3 -m unittest
```

Os casos de ponta a ponta ficam em `casos/`: `N.in` e a saida esperada `N.out`.

## Prazo

Entrega do .ZIP pelo SIGAA ate 15/12/2026, 23:59.
