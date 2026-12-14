# Equipe: Marco Antonio de Vasconcelos Souza Filho (20230047533) e Eliabe Rodrigues Pereira (20230047490)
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


# Posicao do proximo uso da pagina depois da posicao i; se ela nao volta mais, devolve infinito
def proximo_uso(referencias, i, pagina):
    for j in range(i + 1, len(referencias)):
        if referencias[j] == pagina:
            return j
    return float("inf")


# Quando a memoria enche, sai a pagina que vai demorar mais para ser usada de novo
def otm(quadros, referencias):
    memoria = set()  # paginas que estao na ram agora
    faltas = 0

    for i, pagina in enumerate(referencias):
        if pagina in memoria:
            continue
        faltas += 1
        # memoria cheia: olha o futuro e tira a pagina cujo proximo uso esta mais longe
        if len(memoria) == quadros:
            vitima = max(memoria, key=lambda p: proximo_uso(referencias, i, p))
            memoria.remove(vitima)
        memoria.add(pagina)

    return faltas


# Quando a memoria enche, sai a pagina que ficou mais tempo sem uso
def lru(quadros, referencias):
    # paginas que estao na ram, da usada ha mais tempo (inicio) para a mais recente (fim)
    memoria = []
    faltas = 0

    for pagina in referencias:
        if pagina in memoria:
            # acerto: tira da posicao atual para colocar no fim, como a mais recente
            memoria.remove(pagina)
        else:
            faltas += 1
            # memoria cheia: tira a pagina usada ha mais tempo
            if len(memoria) == quadros:
                memoria.pop(0)
        memoria.append(pagina)

    return faltas
