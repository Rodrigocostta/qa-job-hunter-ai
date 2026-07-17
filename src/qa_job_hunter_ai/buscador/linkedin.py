from playwright.sync_api import Page


class LinkedInBuscador:
    """
    Responsável pela busca de vagas no LinkedIn Jobs.
    """

    def __init__(self, page: Page):
        self.page = page


    def buscar_vagas(self, termo: str):

        url = (
            "https://www.linkedin.com/jobs/search/"
            f"?keywords={termo.replace(' ', '%20')}"
        )

        print(f"Acessando LinkedIn Jobs: {url}")

        self.page.goto(url)

        self.page.wait_for_timeout(5000)

        vagas = self.page.locator(
            "h3"
        ).all_inner_texts()

        return vagas