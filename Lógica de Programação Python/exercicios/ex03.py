"""3 - Faça um algoritmo que leia dois valores inteiros A e B, se os valores de A e B forem iguais, deverá somar os dois valores, 
caso contrário devera multiplicar A por B. Ao final de qualquer um dos cálculos deve-se atribuir o resultado a uma variável C e
imprimir seu valor na tela."""

while True: #Enquanto for verdade:
  num_A = int(input("Digite um número inteiro"))
  num_B = int(input("Digite outro número inteiro"))
  if num_A == num_B: #Se num_a for igual a num_b:
    c = num_A + num_B #A nova variável c faz a soma.
    print(c)
  else: #Se não
    c = num_A * num_B
    print(c)
