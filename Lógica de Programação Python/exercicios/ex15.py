#15 - Faça um algoritmo que leia o ano em que uma pessoa nasceu, imprima na tela quantos anos, meses e dias essa pessoa ja viveu. Leve em consideração o ano com 365 dias e o mês com 30 dias.
from datetime import date #aqui será necessário importar a biblioteca date, e usar o módulo datetime

ano_nascimento = int(input("Digite o ano em que você nasceu: "))

data_atual = date.today() #classe método today da classe date que exibe o valor de hoje
data_nasc = date(ano_nascimento, 1, 1) #cria uma data organizada para o Python trabalhar (ano, mês, dia). Vamos trabalhar com valores aproximados não exatos

dias_vividos = (data_atual - data_nasc).days #days = mostra quantos dias existema na diferênça entre as datas

anos = dias_vividos // 365
meses = (dias_vividos % 365)//30 #calculo de meses
dias = (dias_vividos % 365)%30 #calculo de dias

print(f"Você viveu aproximadamente: {anos} anos, {meses} meses e {dias} dias")