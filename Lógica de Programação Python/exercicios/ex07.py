#7 - Faça um algoritmo que leia dois valores booleanos (lógicos) e determine se ambos são VERDADEIRO ou FALSO.

def verificacao (valor1, valor2): #def verificacao = é uma função que faz a verificação dos valores. "(valor1, valor2)" São os parâmetros da função
  if valor1 and valor2:
    return "Ambos são verdadeiros" #Se valor1 e valor2 forem verdadeiros: retorna ""
  elif not valor1 and valor2: #elif aqui entra como um "segundo if"
    return "Ambos sao FALSOS"
  else:
    return "Um é verdadeiro e outro é FALSO" #<-- SE NÃO

b1 = input("Digite True ou False").strip().lower() == "true" #.strip e .lower servem para formatar o texto. .strip: remove espaços em branco no inicio e final da string e .lower converte todas caracteres em minúsculo para padroniza-las
b2 = input("Digite True ou False").strip().lower() == "true"
  
resultado = verificacao(b1, b2) #cria a variável chamando a função de verificação
print(resultado)

 