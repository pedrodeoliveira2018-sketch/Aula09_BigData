def masa (imc):
    print(f'seu imc é {imc}')
    


al = float(input('qual sua Altura ?: '))
ps = float(input('qual seu peso ?: '))


imc =  ps / (al * al)

if imc <= 16.9 :
    print(' muito abaixo do peso') 
    masa(imc)
elif  imc < 18.4 : 
    print('abaixo do peso ')
    masa(imc)
elif imc  < 24.9 :
    print('peso normal')
    masa(imc)
elif imc < 29.9 :
    print('acima do peso')
    masa(imc)
elif imc < 34.9 :
    print('obesidade gral 1')
    masa(imc)
elif imc <= 40 :
    print('obsidade gral 2 ')
    masa(imc)
elif imc > 40 :
    print (' obsidade gral 3')
    masa(imc)

else :
    print('voce morreu ')
