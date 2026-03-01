#2 - Faça um algoritmo para receber um número qualquer e imprimir na tela se o número é par ou ímpar, positivo ou negativo.
while True: #Loop While = "Enquanto for verdadeiro"
  numero_1 = int(input("DIGITE UM NUMERO:"))
  if numero_1 > 0: #Se numero_1 for maior que 0:
    print(f"o número{numero_1} é positivo ")#Sempre utilizar o "f" no print quando for exibir o resultado de uma variável na string.
  else: #"Se não:"
    print(f"o número {numero_1} é negativo")
  
  if numero_1 %2 == 0: #Se for zero, é par
    print("esse número é par")
  else: #Se não
    print("esse número é impar")