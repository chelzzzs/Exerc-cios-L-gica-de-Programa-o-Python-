#8 - Faça um algoritmo que leia três valores inteiros diferentes e imprima na tela os valores em ordem crescente.
def ordenar (lista):#função utilizando uma lista como parâmetro
  lista.sort() #.sort é um método que ordena listas em ordem crescente
  return lista
  

num_1 = int(input("Digite um numero: "))
num_2 = int(input("Digite outro numero: ")) 
num_3 = int(input("Digite mais um: "))

lista = [num_1, num_2, num_3] #cria a lista contendo as váriaveis anteriores
ordenados = ordenar(lista) #variável que chama a função
print(f" A lista em ordem crescente é a seguinte: {ordenados}")
