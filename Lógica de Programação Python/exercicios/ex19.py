#19 - Faça um algoritmo que imprima na tela a tabuada de 1 até 10.

def tabuada(numero):
  print(f"A tabuada do número {numero}: ")
  for i in range (1, 11):
    resultado = numero * i 
    print(f"{numero} x {i} = {resultado}")

numero = int(input("Digite um número para visualizar a sua tabuada: "))
tabuada(numero)
