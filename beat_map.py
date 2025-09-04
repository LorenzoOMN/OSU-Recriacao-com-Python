import os
import pygame as pg

class Map: #classe responsavel pelo mapa do jogo principal
    def __init__(self,main):
        self.main = main #recebe a classe principal
        self.screen = main.screen #recebe a tela
        self.x_tile = main.width / 100 #Criando um "piso" (x do piso)
        self.y_tile = main.height / 100 #Criando um "piso" (y do piso)
        self.filepath = (os.path.dirname(__file__) + "\images\Background.jpg")  #arquivo do fundo do jogo
        self.background = pg.image.load(self.filepath).convert() #carrega a imagem

        self.brightness_effect = pg.Surface((self.main.width, self.main.height)) #superficie do efeito de brilho
        self.brightness_effect.fill("#eead2d") #preenche com amarelo/laranja
        self.brightness_effect.set_alpha(50) #deixa o fundo transparente

        self.highligthed_background = pg.Surface((self.main.width, self.main.height)) #superficie do fundo com brilho
        self.highligthed_background.blit(self.background,(0,0)) #apresenta o fundo do mapa 
        self.highligthed_background.blit(self.brightness_effect,(0,0)) #apresenta o efeito de brilho

        self.sequence_font =  pg.font.SysFont("Valera Round", 500) #fonte da sequencia
        self.sequence_outline_font =  pg.font.SysFont("Valera Round", 520) #fonte da borda da sequencia
        self.multiplier_levels = [] #niveis de multiplicador
        
        self.circle_button = pg.Surface((35 * self.y_tile,20 * self.y_tile), pg.SRCALPHA) #superficie do circulo do botão onde deve ser apertado
        self.center_circle_radius = 10 * self.y_tile #raio do circulo
        self.center_circle_button = (15 * self.x_tile, 13 * self.y_tile) #centro do circulo
        pg.draw.circle(self.circle_button, "white", (20 * self.y_tile,10 * self.y_tile), self.center_circle_radius)  # desenha o botão na superficie
        pg.draw.circle(self.circle_button, "black", (20 * self.y_tile,10 * self.y_tile), self.center_circle_radius, 8)  # borda do botão
        self.circle_button_rect = pg.Rect((self.center_circle_button[0] - 20 * self.y_tile ,self.center_circle_button[1]),(self.circle_button.get_rect().width,20 * self.y_tile)) #retangulo de onde o botão está

        self.multiplier = 0 #multiplicador

    def beatmap(self):  # desenha o mapa
        self.sequence_text = self.sequence_font.render("X" + str(self.main.beat_sequence), True, "white") #texto da sequencia 
        self.sequence_text_outline = self.sequence_outline_font.render("X" + str(self.main.beat_sequence), True, "black") #borda do texto da sequencia
        self.screen.blit(self.background if self.main.glow_effect_timer <= 0 else self.highligthed_background, (0, 0)) #apresenta o fundo na tela, se o temporizador ainda tiver tempo o fundo será com, brilho, se não será normal
        self.screen.blit(self.circle_button,(self.center_circle_button[0] - 20 * self.y_tile,self.center_circle_button[1]))  #apresenta o botão circular na tela
        self.screen.blit(self.sequence_text_outline,(self.x_tile * 50 - (self.sequence_text.get_rect().width / 2), self.y_tile * 50 - (self.sequence_text.get_rect().height / 2),)) #apresenta a borda do texto da sequencia na tela
        self.screen.blit(self.sequence_text,(self.x_tile * 50 - (self.sequence_text.get_rect().width / 2), self.y_tile * 50 - (self.sequence_text.get_rect().height / 2),)) #apresenta o texto de sequencia na tela
    def point_multiplier(self): #conta o multiplicador de ponto
        if self.main.beat_sequence in self.multiplier_levels: #verifica se a sequencia está na lista
            self.multiplier += 1 #se estiver aumenta o multiplicador em 1
            self.multiplier_levels.remove(self.main.beat_sequence) #remove a sequencia da lista de niveis de multiplicador