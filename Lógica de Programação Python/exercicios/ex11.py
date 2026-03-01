#11 Faça um algoritmo que leia quatro notas obtidas por um aluno, calcule a média das nota obtidas, imprima na tela o nome do aluno e se o aluno foi aprovado ou reprovado. Para o aluno ser considerado aprovado sua média final deve ser maior ou igual a 7.

def calculo_nota (nota1, nota2, nota3, nota4):
    return (nota1 + nota2 + nota3 + nota4) /4

aluno = input("Digite seu nome: ")

try: #O try e except é uma estrutura para tratamento de erro. Por exemplo: "Try: tente executar isso: (código)", "Excpet: se acontecer esse erro (ValueError) exiba isso:(código)" 
      nota1 = float(input("Digite sua primeira nota: "))
      nota2 = float(input("Digite sua segunda nota: "))
      nota3 = float(input("Digite sua terceira nota:"))
      nota4 = float(input("Digite sua quarta nota:"))

except ValueError: print("Digite uma nota válida")
for nota in (nota1, nota2, nota3, nota4):#for nota in: "para nota em", nota é o elemento da lista em que será percorrida 
  if nota <= 0 or nota > 10: #então se a nota for menor ou igual a zero ou maior que 10, exibe essa mensagem de erro, evitando que o código quebre caso digitado errado.
    print("Digite uma nota entre 0 e 10.")
      


resultado = calculo_nota(nota1, nota2, nota3, nota4)
if resultado < 7:
   print(f"Você, {aluno} foi reprovado. Sua média: {resultado:.2f}")
else:
  print(f"Você, {aluno} foi aprovado!!! Sua média: {resultado:.2f} :)")