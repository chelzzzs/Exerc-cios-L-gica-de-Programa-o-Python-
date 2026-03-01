#16 - Faça um algoritmo que leia três valores que representam os três lados de um triângulo e verifique se são válidos, determine se o triângulo é equilátero, isósceles ou escaleno.

lado_a = float(input("Digite o valor do lado A: "))
lado_b = float(input("Digite o valor do lado B: "))
lado_C = float(input("Digite o valor do lado C: "))

def verifica(lado_a, lado_b, lado_C):
  return (lado_a + lado_b <= lado_C or
          lado_a + lado_C <= lado_b or 
          lado_b + lado_C <= lado_a)

if lado_a + lado_b <= 0 or lado_a + lado_C <= 0 or lado_b + lado_C <=0:
   print("Os lados devem ser maiores que zero")
elif verifica(lado_a, lado_b, lado_C):
    print("Não é um triângulo")
else:
    if lado_a == lado_b == lado_C:
      print("É um triângulo equilátero")
    elif lado_a == lado_b or lado_a == lado_C or lado_b == lado_C:
      print("É um triângulo isóceles")
    else: 
      print("É um triângulo escaleno")