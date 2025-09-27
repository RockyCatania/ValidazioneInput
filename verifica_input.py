# main.py
from Validator import valida_cap, valida_telefono, valida_email

def main():
    print ("Ciao e benvenuto nel programma di validazione")
    # Richiesta e validazione del CAP
    while True:
        cap = input("Inserisci il tuo codice di avviamento postale (CAP): ")
        if valida_cap(cap):
            print("CAP valido.")
            break
        else:
            print("CAP non valido. Deve essere composto da 5 cifre.")

    # Richiesta e validazione del numero di telefono
    while True:
        telefono = input("Inserisci il tuo numero di telefono con prefisso internazionale (es. +39 1234567890): ")
        if valida_telefono(telefono):
            print("Numero di telefono valido.")
            break
        else:
            print("Numero di telefono non valido. Formato corretto: +[prefisso] [numero].")

    # Richiesta e validazione dell'email
    while True:
        email = input("Inserisci il tuo indirizzo email: ")
        if valida_email(email):
            print("Email valida.")
            break
        else:
            print("Email non valida. Assicurati che sia nel formato corretto.")

# Esegui il programma principale
if __name__ == "__main__":
    main()
