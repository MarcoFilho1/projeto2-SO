# Algoritmos de substituicao de paginas: FIFO, OTM e LRU
#
# Todos recebem o numero de quadros da RAM e a lista de referencias na ordem do arquivo,
# e devolvem o numero de faltas de pagina. Nenhum muda a lista recebida.


# Quando a memoria enche, sai a pagina que entrou primeiro
def fifo(quadros, referencias):
    raise NotImplementedError


# Quando a memoria enche, sai a pagina que vai demorar mais para ser usada de novo
def otm(quadros, referencias):
    raise NotImplementedError


# Quando a memoria enche, sai a pagina que ficou mais tempo sem uso
def lru(quadros, referencias):
    raise NotImplementedError
