from collections import deque


class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None


def pedir_valor(mensaje):
    return input(f"   -> {mensaje}: ").strip()


def construir_arbol():
    raiz_valor = input("Valor de la raiz: ").strip()
    raiz = Nodo(raiz_valor)
    cola = deque([raiz])
    terminar = False

    while cola and not terminar:
        actual = cola.popleft()

        while True:
            opcion = input(
                f"Nodo actual [{actual.valor}] - ¿Agregar (i)zquierdo, "
                f"(d)erecho, (s)iguiente nodo o (t)erminar?: "
            ).strip().lower()

            if opcion == "i":
                if actual.izq is not None:
                    print("   Ya tiene hijo izquierdo.")
                    continue
                actual.izq = Nodo(pedir_valor("Valor para el hijo izquierdo"))
                cola.append(actual.izq)

            elif opcion == "d":
                if actual.der is not None:
                    print("   Ya tiene hijo derecho.")
                    continue
                actual.der = Nodo(pedir_valor("Valor para el hijo derecho"))
                cola.append(actual.der)

            elif opcion == "s":
                break

            elif opcion == "t":
                terminar = True
                break

            else:
                print("   Opcion no valida.")

    return raiz


def recorrido_por_niveles(raiz):
    resultado = []
    cola = deque([raiz])
    while cola:
        nodo = cola.popleft()
        resultado.append(nodo.valor)
        if nodo.izq:
            cola.append(nodo.izq)
        if nodo.der:
            cola.append(nodo.der)
    return resultado


def inorden(nodo):
    if nodo is None:
        return []
    return inorden(nodo.izq) + [nodo.valor] + inorden(nodo.der)


def preorden(nodo):
    if nodo is None:
        return []
    return [nodo.valor] + preorden(nodo.izq) + preorden(nodo.der)


def postorden(nodo):
    if nodo is None:
        return []
    return postorden(nodo.izq) + postorden(nodo.der) + [nodo.valor]


def imprimir_arbol(nodo, prefijo="", es_izq=None):
    if nodo is None:
        return
    etiqueta = "" if es_izq is None else ("I: " if es_izq else "D: ")
    print(prefijo + etiqueta + str(nodo.valor))
    sufijo = "    " if es_izq is None else "     "
    imprimir_arbol(nodo.izq, prefijo + sufijo, True)
    imprimir_arbol(nodo.der, prefijo + sufijo, False)


if __name__ == "__main__":
    raiz = construir_arbol()

    print("\n--- Arbol ---")
    imprimir_arbol(raiz)

    print("\nPor niveles:", recorrido_por_niveles(raiz))
    print("Preorden:   ", preorden(raiz))
    print("Inorden:    ", inorden(raiz))
    print("Postorden:  ", postorden(raiz))