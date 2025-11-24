temp, davl, puls = map(float, input('введите вашу температуру, давление и пульс (через запятую) ').split())

#недомогание
if ((35 < temp < 36) or (37 < temp < 38) or
        (105 < davl < 110) or (130 < davl < 140) or
        (55 < puls < 60) or (100 < puls < 110)):
    print('легкое недомогание')
#врач
elif ((temp < 35 or temp > 38) or
      (davl < 105 or davl > 140) or
      (puls < 55 or puls > 110)):
    print('Требуется врач')

else:
    print('все хорошо')


