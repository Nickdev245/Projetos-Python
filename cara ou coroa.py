import random

while True:
 
    pedido = input("quer jogar cara ou coroa,S/N:")

    conversão = pedido.strip().lower()

    if conversão == 's' or conversão == 'sim':

        caraocoroa = ['cara','coroa']
        caraocoroa1 = random.choice(caraocoroa)
        print(f"{caraocoroa1}")
       

    elif conversão == 'n' or conversão == 'não':
        break


    

