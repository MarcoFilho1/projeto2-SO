# Algoritmos de substituicao de paginas: FIFO, OTM e LRU
#
# Todos recebem o numero de quadros da RAM e a lista de referencias na ordem do arquivo,
# e devolvem o numero de faltas de pagina. Nenhum muda a lista recebida.

from collections import deque


# Quando a memoria enche, sai a pagina que entrou primeiro
def fifo(quadros, referencias):
    memoria = set()  # paginas que estao na ram agora
    ordem = deque()  # ordem de chegada das paginas; a da esquerda entrou primeiro
    faltas = 0

    for pagina in referencias:
        # acerto: no fifo a ordem nao muda
        if pagina in memoria:
            continue
        faltas += 1
        # memoria cheia: tira a pagina mais antiga para abrir espaco
        if len(memoria) == quadros:
            memoria.remove(ordem.popleft())
        memoria.add(pagina)
        ordem.append(pagina)

    return faltas


# Quando a memoria enche, sai a pagina que vai demorar mais para ser usada de novo
def otm(quadros, referencias):
    raise NotImplementedError


# Quando a memoria enche, sai a pagina que ficou mais tempo sem uso
def lru(quadros, referencias):
    raise NotImplementedError
