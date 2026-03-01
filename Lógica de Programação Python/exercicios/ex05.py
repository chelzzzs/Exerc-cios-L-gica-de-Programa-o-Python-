#5 - Faça um algoritmo que leia o valor do salário mínimo e o valor do salário de um usuário, calcule quantos salários mínimos esse usuário ganha e imprima na tela o resultado. (Base para o Salário mínimo R$ 1.293,20).
while True:
  salario_usuario = float(input("Digite o valor do salário do usuário: "))#Float = números flutuantes, permite a entrada com pontuação
  salario_minimo = 1293.20

  calculo_salario = salario_usuario / salario_minimo #Divide duas variáveis

  if salario_usuario < 0: #Condicionais
    print("Salário inválido. Tente novamente")
  else: 
    print(f"O valor do salário deste usuário corresponde aproximadamente a {calculo_salario:.2f} salários mínimos")