def es_email_valido(email):
    return "@" in email
def programa_email():
    email = input("Ingresa tu dirección de correo electrónico: ")
    if es_email_valido(email):
        print("Dirección válida.")
    else:
        print("Dirección inválida. Falta el símbolo '@'.")

programa_email()