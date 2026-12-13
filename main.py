# Equipe: Marco Antonio de Vasconcelos Souza Filho (20230047533) e Eliabe Rodrigues Pereira (20230047490)
# Programa principal: le a entrada, roda os tres algoritmos e imprime as faltas de pagina
import sys

from algoritmos import fifo, otm, lru


# Le o texto da entrada e devolve (quadros, referencias)
def ler_entrada(texto):
    # o bloco de notas do windows as vezes coloca um caractere invisivel no inicio
    texto = texto.replace("\ufeff", "")
    # split() ignora espacos no fim das linhas e linhas vazias
    numeros = [int(x) for x in texto.split()]
    # o primeiro numero e a quantidade de quadros, o resto sao as referencias
    return numeros[0], numeros[1:]


# Le os quadros e as referencias, roda FIFO, OTM e LRU e imprime uma linha para cada um
def main():
    # le do arquivo passado como argumento, ou do terminal se nao passar nada
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as arquivo:
            texto = arquivo.read()
    else:
        texto = sys.stdin.read()

    quadros, referencias = ler_entrada(texto)

    for sigla, algoritmo in [("FIFO", fifo), ("OTM", otm), ("LRU", lru)]:
        print(sigla, algoritmo(quadros, referencias))


if __name__ == "__main__":
    main()
