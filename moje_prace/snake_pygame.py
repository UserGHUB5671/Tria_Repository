#projekt Snake - Pygame
import pygame


sirka = 600
vyska = 400
velikost_policka = 20
rychlost_FPS = 9
barva_pozadi = (0, 191, 255)

barva_hlavy = (166, 227, 161)
barva_tela = (64, 160, 43)


class SnakeGame:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("Had (Snake) - Pygame")

        self.okno = pygame.display.set_mode((sirka, vyska))
        self.hodiny = pygame.time.Clock()
        self.bezi = True
        self.nova_hra()

    def nova_hra(self) -> None:
            """Nastavení výchozí stav hry."""
            zacatek_x = (sirka // 2 // velikost_policka) * velikost_policka
            zacatek_y = (vyska // 2 // velikost_policka) * velikost_policka

            self.had =[
                (zacatek_x, zacatek_y),
                (zacatek_x - velikost_policka, zacatek_y),
                (zacatek_x - 2 * velikost_policka, zacatek_y),
            ]

    def zpracuj_udalosti(self) -> None:
        """Zpracuje vstupy z klávesnice a zavření okna."""
        for udalost in pygame.event.get():
            if udalost.type == pygame.QUIT:
                self.bezi = False
            elif udalost.type == pygame.KEYDOWN:
                if udalost.key == pygame.K_ESCAPE:
                    self.bezi = False

    def vykresli(self) -> None:
        """Vykreslí herní plochu."""
        self.okno.fill(barva_pozadi)
        #had
        for poradi, (x,y) in enumerate(self.had):
            barva = barva_hlavy if poradi  == 0 else barva_tela
            obdelnik = pygame.Rect(
                x+1,
                y+1,
                velikost_policka-2,
                velikost_policka-2,
            )
            pygame.draw.rect(self.okno, barva, obdelnik)

    def spust(self) -> None:
        """Hlavní herní smyčka."""
        while self.bezi:
            self.zpracuj_udalosti()
            self.vykresli()
            self.hodiny.tick(rychlost_FPS)

        pygame.quit()

        self.nova_hra()

    def nova_hra(self) -> None:
        """Nastaví výchozí stav hry."""
        zacatek_x = (sirka // 2 // velikost_policka) * velikost_policka
        zacatek_y = (vyska // 2 // velikost_policka) * velikost_policka

        self.had = [
            (zacatek_x, zacatek_y),
            (zacatek_x - velikost_policka, zacatek_y),
            (zacatek_x - 2 * velikost_policka, zacatek_y),
        ]

    def zpracuj_udalosti(self) -> None:
        """Zpracuje vstupy z klávesnice a zavření okna."""
        for udalost in pygame.event.get():
            if udalost.type == pygame.QUIT:
                self.bezi = False
            elif udalost.type == pygame.KEYDOWN:
                if udalost.key == pygame.K_ESCAPE:
                    self.bezi = False

    def vykresli(self) -> None:
        """Vykreslí herní plochu."""
        self.okno.fill(barva_pozadi)

        # Had
        for poradi, (x, y) in enumerate(self.had):
            barva = barva_hlavy if poradi == 0 else barva_tela
            obdelnik = pygame.Rect(
                x + 1,
                y + 1,
                velikost_policka - 2,
                velikost_policka - 2,
            )
            pygame.draw.rect(self.okno, barva, obdelnik)

        pygame.display.flip()

    def spust(self) -> None:
        """Hlavní herní smyčka."""
        while self.bezi:
            self.zpracuj_udalosti()
            self.vykresli()
            self.hodiny.tick(rychlost_fps)

        pygame.quit()


def hlavni() -> None:
    hra = SnakeGame()
    hra.spust()


if __name__ == "__main__":
    hlavni()