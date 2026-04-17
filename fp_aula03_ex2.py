# Autor - Arthur Dias


temperatura = float(input('Insira a temperatura'))

if temperatura <= 20:
    input(f'A temperatura está fria - {temperatura: .1f}°')
else: 
    input(f'A temperatura está quente - {temperatura: .1f}°')