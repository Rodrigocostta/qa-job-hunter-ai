from qa_job_hunter_ai.navegador.navegador import Navegador
from qa_job_hunter_ai.buscador.linkedin import LinkedInBuscador


def main():

    navegador = Navegador()

    navegador.iniciar()

    buscador = LinkedInBuscador(
        navegador.page
    )

    vagas = buscador.buscar_vagas(
        "QA Júnior"
    )

    print("\nVagas encontradas:")

    for vaga in vagas:
        print("-", vaga)

    navegador.finalizar()


if __name__ == "__main__":
    main()