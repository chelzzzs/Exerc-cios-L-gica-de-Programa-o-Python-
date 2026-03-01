#Faça um algoritmo que receba um valor inteiro e imprima na tela a sua tabuada.

numero = int(input("Digite um número para ver a sua tabuada: "))
print(f"/nTabuada do: {numero}/n")
for i in range(1, 11): #range diferente da lista não guarda todos os números, ele gera uma sequência (inicio, fim). Sempre começando do índicie 0 (por isso 11 no final)
  print(f"{numero} x {i} = {numero * i}") #{numero} = exibe variável número, {i} exibe o item da range e {numero * i} o calculo