from triage.Line import Line

def main():
    triage_line = Line()
    while True:
        print("\n===== MENU =====")
        print("1 - Adicionar paciente a fila")
        print("2 - Mostrar pacientes na fila")
        print("3 - Chamar paciente")
        print("4 - Sair")

        option = int(input("Escolha uma opção: "))

        if option == 1:
            triage_line.inserir()

        elif option == 2:
            triage_line.imprimirListaEspera()

        elif option == 3:
            triage_line.atenderPaciente()

        elif option == 4:
            print("Encerrando o programa...")
            break

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()