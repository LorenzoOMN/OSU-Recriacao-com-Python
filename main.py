import pygame as pg
import os
import sys

from song_menu import menu
from functions import *

from screens import Screens
from beats import Beats
from beat_map import Map

class Game: #classe responsavel pela logica do jogo principal
    def __init__(self):
        pg.init() # Inicializa os modulos do pygame
        self.clock = pg.time.Clock() # É a variavel onde vai ficar armazenado o fps do maximo do programa
        self.screen = pg.display.set_mode((0,0), pg.FULLSCREEN) # Criando uma tela com as dimensoes do monitor para ficar em tela cheia
        self.height = self.screen.get_height() #Armazenando a altura do monitor em uma variavel
        self.width = self.screen.get_width() #Armazenando a largura do monitor em uma variavel

        self.game_start = self.song_ended = False   #Controlam em que etapa o jogo está (se está no menu, no jogo ou nos resultados)
        self.beat_sequence = 0 # Armazena quantos beats foram apertados em seguida
        self.glow_effect_timer = 0 # Armazena o tempo que o brilho após clickar um beat deve ficar
        self.clicked_beats = 0 #Armazena quantos beats foram clickados
        self.missed_beats = 0 #Armazena quantos beats passaram sem serem clickados
        self.multiplier = 1 #Arnazena qual o multiplicador de pontos dependendo da sequencia 
        
        self.screens = Screens(self) #Cria uma variavel pertencente a classe Screens que guarda quase todas as telas do jogo e essa classe recebe essa classe principal através do self
        self.main_map = Map(self) #Cria uma variavel pertencente a classe map que guarda a tela principal e essa classe recebe essa classe principal através do self
        while True: #cria um loop infinito
            self.run() #roda o codigo pricipal
    
    def preparation_screen(self): #prepara as variaveis necesárias pro jogo
        self.screens.start_screen() #desenha a tela de inicio
        pg.display.update() #atualiza a tela
        
        for event in pg.event.get(): #percorre todos os eventos
            if event == pg.QUIT: #se o evento for quit
                sys.exit() #encerra o programa
            if event.type == pg.KEYDOWN: #se o evento for uma tecla
                if event.key == pg.K_SPACE:  # ve se a tecla é o espaço
                    self.song_selected = False  # acaba o loop e volta ao original
                    self.game_start = True  # começa o loop do jogo
                    self.main_map.beatmap() #apresenta a tela do jogo
                    pg.display.update()  # atualiza a tela
                    pg.mixer.music.play()  # começa a tocar a musica
                    self.song_time_start = (pg.time.get_ticks() + 1000) #pega o tempo de inicio da musica e adiciona 1000 para que a musica esteja sincronizada com o tempo que os beats levam para chegar no botão
                    self.song_time_elapsed = 0 #inicia o tempo percorrido da musica
                    
    def loading_song(self): #carrega a musica
        self.screens.loading_screen() #apresenta a tela de carregamento
        self.refresh_timing = 0 #tempo para refrescar a tela
        file = os.path.dirname(__file__) + "\songs_and_icons" + self.song #arquivo da musica
        pg.mixer.music.load(file) #carrega a musica
        pg.mixer.music.set_volume(0.05) # coloca o volume em 5%

    def game(self): #jogo principal
        if (self.song_time_elapsed - self.refresh_timing >= 16):  # refresca o beat a cada 16 milisegundos
            self.refresh_timing = self.song_time_elapsed  # salva a ultima vez q o mapa foi refrescado

        self.time_control = pg.time.get_ticks() #marca o tempo passado
        
        if (self.time_control - self.song_time_start >= 1000): #ve se passou 1 segundo desde a ultima atualização no tempo 
            self.song_time_elapsed += 16.5  #adiciona o tempo entre cada frame

        self.glow_effect_timer -= 1 #temporizador do efeito de brilho do fundo

        self.main_map.beatmap()  # redesenha o mapa
        if (self.song_time_elapsed in self.beat_aspects.beat_times):  # verifica se tem um beat no tempo passado
            self.beat_aspects.beat_spawn(self.beat_aspects.beat_times.index(self.song_time_elapsed)) #se tiver configura o beat como "running"

        if self.song_time_elapsed - self.refresh_timing >= 16:  # se passou 16 milisegundos atualiza a posição dos beats
            for beat in self.beat_aspects.beats: #percorre todos os beats
                if beat[3] == "running" or beat[3] == "passed": #verifica se o beat está correndo ou se ja passou
                    if beat[4][0] < 0: #verifica se o x do beat for menor que 0 masca o beat como saido
                        beat[3] = "exited"  # marca o beat como saido

                    if (beat[4][0] <= self.main_map.center_circle_button[0] - self.main_map.center_circle_radius and beat[4][0] > 0): #verifica se o beat ja passou o botão e ainda não saiu da tela
                        beat[3] = "passed"  # marca o beat como passado
                        self.beat_sequence = 0 #redefine a sequence pra 0
                    
                    self.beat_aspects.beat_movement(beat)  # move o beat e redesenha eles
            
            pg.display.update() #atualiza a tela

        for (event) in pg.event.get():  # percorre todos os eventos
            if event.type == pg.KEYDOWN: #se for uma tecla
                self.beat_press(event) #marca o beat ques estiver na area como clickado
        
        if(self.beat_aspects.beats[self.song_size][3] == "exited" or self.beat_aspects.beats[self.song_size][3] == "clicked"): #verifica se o ultimo beat ja saiu ou ja foi clickado
            self.main_map.beatmap() #apresenta o mapa vazio
            pg.display.update() #atualiza a tela
            pg.time.wait(1000) #espera 1 segundo
            self.reset_variables() #reseta as variaveis para repetir o jogo

        self.clock.tick(60) #faz o jogo ter 60 fps

    def results(self): #tela que mostra o resultado da partida
        self.point_counter_results() #conta os pontos
        self.screens.point_screen() #tela em que mostra os resultados
        pg.display.update() #atualiza a tela
        while not self.screens.quit_point_screen: #enquanto a pessoa nao clickar no botão de pronto
            for event in pg.event.get():   #percorre todos os eventos
                self.screens.point_screen_update_box(event) #atualiza a caixa de texto com o nome
        self.screens.quit_point_screen = False #reinicia essa variavel para o proximo loop
    
    def beat_press(self,event): #pega o click do beat
        if event.key == pg.K_c or event.key == pg.K_x:  # verifica se é um dos inputs aceitos
            beat_category, beat_pos, index = last_passed(self.beat_aspects.beats,self.width,self.height) #pega tudo que precisa do ultimo beat
            if(beat_category != None): #se tiver um beat
                if (self.main_map.circle_button_rect.collidepoint(beat_pos) or self.main_map.circle_button_rect.collidepoint(beat_pos[0] + self.height / 5 , beat_pos[1])):  # verifica as duas extremidades do beat e ve se alguma delas está em cima do botão
                    if beat_category == "Bass" and event.key == pg.K_c: #se for um grave e a tecla for a certa
                        self.beat_aspects.beats[index][3] = "clicked"  # marca como clickado
                    elif(beat_category == "Treble" and event.key == pg.K_x): #se for um agudo e a tecla for a certa
                        self.beat_aspects.beats[index][3] = "clicked"  # marca como clickado
                    self.beat_sequence += 1 # adiciona 1 a sequencia
                    self.glow_effect_timer = 50 #reinicia o temporizador de brilho
                if(self.beat_aspects.beats[index][3] != "clicked"): #se o beat não estiver clickado
                    self.beat_sequence = 0 #reinicia a sequencia

    def reset_variables(self): #reinicia as variaveis para outro loop
        self.game_start = False 
        self.song_selected = False
        self.song_ended = True
        self.beat_sequence = 0
    
    def point_counter_results(self):  # conta os pontos
        for beat in self.beat_aspects.beats: #percorre todos os beats
            if beat[3] == "clicked": #se o beat for clickado
                self.beat_sequence += 1 #aumenta 1 na sequencia
                self.main_map.point_multiplier() #verifica o multiplicador
                self.screens.points += (100 * self.multiplier)  # multiplica cada beat(100) pelo multiplicador
                self.clicked_beats += 1 #conta quantos beat foram clicados

            if beat[3] != "clicked":
                self.screens.sequences.append(self.beat_sequence) #guarda todas as sequencias
                self.beat_sequence = 0 #reinicia a sequencia
                self.multiplier = 1 #reinicia o multiplicador para 1
                self.missed_beats += 1 #conta quantos beat foram perdidos
        self.screens.sequences.append(self.beat_sequence) #armazena a ultima sequencia
    def run(self): #roda todas as funções em ordem

        self.song, self.song_selected, self.song_name = menu(self.screen, self.width, self.height) #tela em que a musica é selecionada ou adicionada
        
        if self.song_selected: #se uma musica for selecionada
            self.loading_song() #carrega a musica
            self.beat_aspects = Beats(self) #carrega os beats
            self.song_size = len(self.beat_aspects.beats) - 1 #ve quantos beats tem na musica

        while self.song_selected:  
            self.preparation_screen() #espera o usuario apertar espaço para começa
        
        self.main_map.beatmap()  # inicia o mapa

        while self.game_start:  # enquanto o jogo ainda estiver rodando
            self.game() #faz tudo dentro do jogo
        
        if self.song_ended: #se o jogo acabou
            self.results() #mostra os resultados

game = Game() #inicia a classe game


