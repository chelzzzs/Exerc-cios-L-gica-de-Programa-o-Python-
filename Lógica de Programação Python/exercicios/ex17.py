#17 - Faça um algoritmo que leia uma temperatura em Fahrenheit e calcule a temperatura correspondente em grau Celsius. Imprima na tela as duas temperaturas.Fórmula: C = (5 * ( F-32) / 9)

def fahrenheit_para_celsius(F):
  return (5 * ( F-32) / 9)
try:
  F = float(input("Digite a temperatura em F: "))
  C = fahrenheit_para_celsius(F)

  print(f"A temperatura F:{F} convertida para C é: {C:.2f} graus")
except ValueError:
   print("Digite uma opcão válida")