# Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade de tinta necessária para pintá-la, sabendo que, cada litro de tinta pinta uma área de 2m ao quadrado.

largura = float (input('Digite a Largura da Parede: '))
altura = float (input('Digite a Altura da Parede: '))

area = largura * altura
tinta = area / 2

print('A área da sua parede é de: {} m ao quadrado'.format(area))
print(' E você precisa de {} litros de tinta.'.format(tinta))

#Feito
