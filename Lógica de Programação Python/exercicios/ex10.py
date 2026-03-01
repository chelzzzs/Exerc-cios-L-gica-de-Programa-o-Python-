# 10 - Faça um algoritmo que leia três notas obtidas por um aluno, e imprima na tela a média das notas.

nota_1 = float(input("Digite a primeira nota"))
nota_2 = float(input("Digite a segunda nota"))
nota_3 = float(input("Digite a terceira nota"))

media = (nota_1 + nota_2 + nota_3) / 3 #calculo padrão de média

print(f"Sua média final é {media:.2f}")