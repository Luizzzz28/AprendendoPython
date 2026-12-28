#Para verificar o tamanho real você pode usar a função getsizeof() do módulo sys.

import sys

x = 10
print("O valor de x é:", x, "e seu tamanho é:", sys.getsizeof(x), "bytes")  # Isso mostrará o tamanho real do objeto inteiro em bytes.

y = 3.14
print("O valor de y é:", y, "e seu tamanho é:", sys.getsizeof(y), "bytes")  # Isso mostrará o tamanho real do objeto float em bytes.

palavra = "Python"
print("O valor de palavra é:", palavra, "e seu tamanho é:", sys.getsizeof(palavra), "bytes")  # Isso mostrará o tamanho real do objeto string em bytes.

ativo = True
print("O valor de ativo é:", ativo, "e seu tamanho é:", sys.getsizeof(ativo), "bytes")  # Isso mostrará o tamanho real do objeto booleano em bytes.

#pode sempre testar o tipo de um valor utilizando o comando type()

print("\nTipos de dados:")
print("x: " + str(type(x)))  # Isso mostrará <class 'int'>, indicando que x é um inteiro.
print("y: " + str(type(y)))  # Isso mostrará <class 'float'>, indicando que y é um número de ponto flutuante.
print("palavra: " + str(type(palavra)))  # Isso mostrará <class 'str'>, indicando que palavra é uma string.
print("ativo: " + str(type(ativo)))  # Isso mostrará <class 'bool'>, indicando que ativo é um booleano.