
usuario = input("Digite o nome do usuário: ")
senha = input('Digite a senha: ')

# AND - Ambas as condições devem ser verdadeiras
# Para que o resultado seja verdadeiro
if usuario == "admin" and senha == "A senha é senha":
    print("Acesso permitido, bem vindo!")
else:
    print("Acesso negado!")