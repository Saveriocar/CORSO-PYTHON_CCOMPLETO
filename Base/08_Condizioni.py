""" Condizione if, elif, else

    if (condizione):
        blocco di codice   
    else:
        blocco di codice


    if (condizione):
        blocco di codice   
    elif (condizione):
        blocco di codice    
    else:
        blocco di codice

"""
"""
cliente = input("Hai una prenotazione? ")
if cliente == "si":
    print("Ok")
else:
    print("non ci sono posti")
"""

candidato = input("Quanti anni hai? ")
if int(candidato) <18:
    print("Sei troppo piccolo ")
elif int(candidato) >=18 and int(candidato) <=50:
    print("Puoi partecipare") 
    nome_candidato = input("Come ti chiami? ") 
    print(f"Benvenuto {nome_candidato} ")  
else:
    print("Sei troppo grande")    