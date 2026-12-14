# Escreva um programa que leia um valor em metros, e o exiba convertido em centimetros e milímetros.

metro = float (input('Escreva o valor em metros: '))
cen = float (metro * 100)
mili = float (metro * 1000)

print('{} metros em centímetos é {}, e em milímetros é {}'.format(metro,cen,mili))

#Feito