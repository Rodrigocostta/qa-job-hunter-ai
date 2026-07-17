from playwright.sync_api import Page


class LinkedInBuscador:

    def __init__(self, pagina: Page):
        self.pagina = pagina

    def buscar_vagas(self, termo):

        url = (
            "https://www.linkedin.com/jobs/"
            f"search/?keywords={termo}"
        )

        print(f"Acessando: {url}")

        self.pagina.goto(url)

        self.pagina.wait_for_timeout(5000)

        vagas = self.pagina.locator(
            "h3"
        ).all_inner_texts()

        return vagas