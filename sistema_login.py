#importa biblioteca para transformar senha em vazio
import getpass 
# Configurações iniciais - Agora definindo via input
print("--- Configuração do Sistema login ---")
usuario_correto = input("Defina o nome de usuário: ")
senha_correta = getpass.getpass("Defina a senha: ")

tentativas_maximas = 3
contador = 0

# Início do sistema de login
print("\n" + "="*20)
print("--- Sistema de Login ---")

while contador < tentativas_maximas:
    # O f-string ajuda a mostrar o número da tentativa atual
    usuario = input(f"\nTentativa {contador + 1}/{tentativas_maximas} - Usuário: ")
    senha = getpass.getpass("Senha: ")

    if usuario == usuario_correto and senha == senha_correta:
        print("\n[SUCESSO] Acesso liberado!")
        break  # Sai do while e ignora o else
    
    contador += 1
    # Aviso de erro apenas se ainda houver tentativas
    if contador < tentativas_maximas:
        print(f"Incorreto! Você ainda tem {tentativas_maximas - contador} tentativa(s).")

else:
    # Executa apenas se o while chegar ao fim sem o 'break'
    print("\n[ERRO] Acesso bloqueado por excesso de tentativas.")

print("--- Fim do Programa ---")
