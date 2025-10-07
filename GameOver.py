import Menu
import Constantes
import sys

class GameOver(Menu.BaseMenu):
    def __init__(self):
        super().__init__("GameOver", 'Fonte/Fonte.ttf', 80, 120)
        self.opcoes_menu = ["Reiniciar", "Mapa", "Inicio"]

    def selecionar_opcao(self):
        if self.opcao_selecionada == 0:
            import Fase_aviao
            volta = Fase_aviao.Fase1(200, 300)
            volta.fase1rodando()
        elif self.opcao_selecionada == 1:
            import Mapa
            volta = Mapa.Mapa(416, 189, 8)
            volta.loop_mapa()
         
        elif self.opcao_selecionada == 2:
            import Menu
            volta = Menu.MenuPrincipal()
            volta.loop_principal()

    
    @property
    def fase(self):
        return self._fase

    @fase.setter
    def fase(self, value):
        if isinstance(value, int) and value > 0:
            self._fase = value
        else:
            raise ValueError("A fase deve ser um número inteiro positivo.")

gameover = GameOver()
gameover.loop_principal()
