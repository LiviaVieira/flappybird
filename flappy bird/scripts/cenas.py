import pygame
from scripts.cano import Cano
from scripts.jogador import Jogador
from scripts.interfaces import Texto
from scripts.interfaces import Botao


class Partida:
    def __init__(self, tela):
        self.tela = tela
        self.jogador = Jogador(tela, 100, 100)
        self.cano = Cano(tela)
        self.estado = "partida"

    def atualizar(self):
        self.estado = "partida"
        self.jogador.atualizar()
        self.cano.atualizar()


        if self.cano.detectarColisao(self.jogador.getRect()):
            self.estado = "Menu"
            self.jogador.posicao = (100, 100)
            self.cano.x = self.tela.get_width()


            self.jogador.desenhar()
            self.cano.desenhar()