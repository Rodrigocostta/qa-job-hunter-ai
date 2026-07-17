from qa_job_hunter_ai.navegador.navegador import Navegador


def main():

    navegador = Navegador()

    navegador.iniciar()

    navegador.acessar("https://example.com")

    input("\nPressione ENTER para fechar o navegador...")

    navegador.finalizar()


if __name__ == "__main__":
    main()