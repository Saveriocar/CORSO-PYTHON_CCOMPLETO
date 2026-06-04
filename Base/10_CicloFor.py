""" 
    Ciclo for e funzione range()
    range(5) -> genera i numeri da (0 a 4)
    range(6) -> genera i numeri da (0 a 5)
    range(2, 7, 2) -> genera i numeri da (2, 4, 7)
    
    
    print('ciao')
    print('ciao')
    print('ciao')
    print('ciao')
    print('ciao')
    print('ciao')

    for valore default(i) in range(numero(5)):
        print(f'messagio: {i}')
    
"""
"""
for i in range(5):
    print(f'Sono il numero: {i}')


numeri = 5
print(f'\nTavolo di moltiplicazione {numeri}\n')
for i in range(1, 12):
    risultato = numeri * i
    print(f"{numeri} x {i} = {risultato}")
"""

"""
numeri = 10
print(f'\nTavolo di moltiplicazione {numeri}\n')
for i in range(1, 11):
    risultato = numeri * i
    print(f"{numeri} x {i} = {risultato}")
"""

print(f'\nTavolo di moltiplicazione Completa da 1 a 11\n')
for i in range(1, 12):
    for j in range(1, 12):
        risultato = i * j
        print(f'{i} x {j} = {risultato}', end='\n')
    print()
    
