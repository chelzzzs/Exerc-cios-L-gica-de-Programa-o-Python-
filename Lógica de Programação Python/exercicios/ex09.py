# 9 - Faça um algoritmo que calcule o IMC (Índice de Massa Corporal) de uma pessoa, leia o seu peso e sua altura e imprima na tela sua condição de acordo com a tabela abaixo: Fórmula do IMC = peso / (altura) ²
while True:#loop "enquanto for verdadeiro"
  def calcular_imc (peso, altura):#função + parâmetros
    return peso / altura**2 #calculo padrão de IMC

  peso = int(input("Digite seu peso: "))
  altura = float(input("Digite a sua altura: "))
  imc = calcular_imc (peso, altura) #variável que chama a função

  if imc < 18.5: #condicionais de acordo com o resultado
    print("Voce esta abaixo do peso")  
  elif imc < 24.9:
    print("Voce esta no peso ideal")
  elif imc < 29.9:
    print("voce esta levemente acima do peso")  
  elif imc < 34.9:
    print("Obesidade grau |")
  elif imc < 39.9:
    print("Obesidade grau ||")
  elif imc >= 40:
    print("voce esta com obesidade morbida")

  print(f"Seu IMC é {imc:.2f}")