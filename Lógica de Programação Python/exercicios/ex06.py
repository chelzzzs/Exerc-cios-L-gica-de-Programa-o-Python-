#6 - Faça um algoritmo que leia um valor qualquer e imprima na tela com um reajuste de 5%.

valor = int(input("Digite qualquer valor"))
reajuste = valor + (valor * 5/100)#Calcula o valor de 5% da variável "valor" e soma com ela mesma.
print(f"O valor com um ajuste de 5% corresponde a {reajuste}")