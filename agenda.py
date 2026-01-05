import json
import os

ARQUIVO = "agenda.json"

def carregar_agenda():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)
def salvar_agenda(agenda):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(agenda, arquivo, indent=4, ensure_ascii=False)

def menu():
    while True:
        opcao = input('''
================ AGENDA PYTHON v2.0 =================
[1] Cadastrar contato
[2] Listar contatos
[3] Deletar contato
[4] Buscar contato
[5] Sair
====================================================
Escolha uma opção:
''')
        if opcao == "1":
            cadastrarContato()
        elif opcao == "2":
            listarContato()
        elif opcao == "3":
            deletarContato()
        elif opcao == "4":
            buscarContato()
        else:
            print("Fechando agenda")

def cadastrarContato():
    agenda = carregar_agenda()
    idContato = input("ID do contato: ")
    nome = input("Nome: ")
    telefone = input("Telefone: ")
    email = input("Email: ")
    contato = {
        "id": idContato,
        "nome": nome,
        "telefone": telefone,
        "email": email
    }
    agenda.append(contato)
    salvar_agenda(agenda)
    print(" Contato cadastrado com sucesso!")

def listarContato():
    agenda = carregar_agenda()
    if not agenda:
        print("📭 Nenhum contato cadastrado.")
        return
    for contato in agenda:
        print(f"""
ID: {contato['id']}
Nome: {contato['nome']}
Telefone: {contato['telefone']}
Email: {contato['email']}
--------------------------
""")

def deletarContato():
    idExcluir = input("Digite o ID do contato: ")
    agenda = carregar_agenda()
    nova_agenda = [c for c in agenda if c["id"] != idExcluir]
    if len(nova_agenda) == len(agenda):
        print("Contato não encontrado.")
    else:
        salvar_agenda(nova_agenda)
        print(" Contato removido com sucesso!")


def buscarContato():
    nomeBusca = input("Digite o nome do contato: ").lower()
    agenda = carregar_agenda()
    encontrado = False
    for contato in agenda:
        if nomeBusca in contato["nome"].lower():
            print(contato)
            encontrado = True
    if not encontrado:
        print("Contato não encontrado.")


def Sair():
    exit()

def main():
    menu()

main()