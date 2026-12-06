import pygame

# Nastavení hry

sirka = 600
vyska = 400
rychlost_FPS = 9


class SnakeGame:
    def __init__(self) -> None:



        def zpracuj_udalosti(self) -> None:
         """Zpracuje vstupy z klávesnice a zavření okna."""
         for udalost in pygame.event.get():
                if udalsot.type == pygame.QUIT:
                    self.bezi = False
                elif udalost.type == pygame.KEYDOWN:
                    if udalost.key == pygame.K_ESCAPE:
                        self.bezi = False


        def spust(self) -> None:
            """Hlavní herní smyčka."""
            while self.bezi:
                self.zpracuj_udalosti()
                self.hodiny.tick(rychlost_FPS)


                pygame.quit()
        pygame.init()
        pygame.display.set_caption("Had (Snake) - Pygame")

        self.okno = pygame.display.set_mode((sirka, vyska))
        self.hodiny = pygame.time.Clock()
        self.bezi = True


def hlavni() -> None:
    hra = SnakeGame()


if __name__ == "__main__":
    hlavni()