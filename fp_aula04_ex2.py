idade = input("Qual a sua idade?: ")
credencial = input("Você tem credencial? (sim)/(não)")

if idade >= 18 and credencial == "sim":
    print("Acesso permitido")
else:
    print('Acesso negado')
    
 