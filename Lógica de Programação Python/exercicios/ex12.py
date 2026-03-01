# 12 - Faça um algoritmo que leia o valor de um produto e determine o valor que deve ser pago, conforme a escolha da forma de pagamento pelo comprador e imprima na tela o valor final do produto a ser pago. Utilize os códigos da tabela de condições de pagamento para efetuar o cálculo adequado.

carro_kwid = 70.000

pix = carro_kwid - (carro_kwid * 0.15)#calculo de menos 15%
credito_avista = carro_kwid - (carro_kwid *0.10)#calculo de menos 10%
parcelado_2 = carro_kwid
parcelado_3 = carro_kwid + (carro_kwid*0.10)#calculo de acréscimo de 10%

print("///SELECIONE UMA DAS FORMAS DE PAGAMENTO///")
print("CARRO KWID 2020: 70.000")
print(f"1 - Pix. Desconto de 15% (Valor total:{pix:.3f})")#.3f formata a exibição do número para três 0 após o ponto.
print(f"2 - Crédito à vista. Com desconto de 10% (Valor total:{credito_avista:.3f})")
print(f"3 - Crédito parcelado em 2x.(Valor tota: {parcelado_2:.3f})")
print(f"4 - Crédito em 3x ou mais. (Valor total: {parcelado_3:.3f})")

while True:
  user_response = input("Qual a forma de pagamento gostaria de fazer?")
  if user_response == "1":
      print(f"Seu pagamento será via Pix. No valor de {pix:.3f}")
      break #break serve para quebrar o loop While caso se encaixe na condicional
  elif user_response == "2":
      print(f"Seu pagamento será no crédito à vista. No valor total de {credito_avista:.3f}")
      break
  elif user_response == "3":
      print(f"Seu pagamento será parcelado em 2 vezes ou mais. No valor total de {parcelado_2:.3f}")
      break
  elif user_response == "4": 
      print(f"Seu pagamento será parcelado em 3 ou mais vezes. No valor total de {parcelado_3:.3f}")
      break
  else:
      print("Por favor digite uma opção válida") 