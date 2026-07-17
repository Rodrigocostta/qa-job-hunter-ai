from playwright.sync_api import sync_playwright


class Navegador:
    """Responsável por controlar o navegador."""

    def __init__(self):
        self.playwright = None7
        self.browser = None
        self.page = None

    def iniciar(self):
        self.playwright = sync_playwright().start()

        self.browser = self.playwright.chromium.launch(
            headless=False
        )

        self.page = self.browser.new_page()

    def acessar(self, url: str):
        self.page.goto(url)

    def finalizar(self):
        self.browser.close()
        self.playwright.stop()