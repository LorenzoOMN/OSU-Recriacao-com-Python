import pygame as pg
import librosa
import os
import numpy as np
from functions import clean_floats, myround


class Beats:# classe responsável por gerenciar os beats
    def __init__(self, main):
        self.main = main #recebe a classe principal
        self.screen = main.screen #recebe a tela
        self.frequencies = []  # lista para armazenar as frequencias dos beats
        self.beat_category = []  # lista para armazenar as categorias dos beats (Treble, Bass ou None)
        self.beats = []  # lista para armazenar informações sobre os beats (tempo, categoria, superfície, estado, posição)
        self.new_times = []  # lista para armazenar os novos tempos dos beats (os tempos arredondados para 16)
        self.x_tile = main.width / 100  #Criando um "piso" (x do piso)
        self.y_tile = main.height / 100  #Criando um "piso" (y do piso)
        self.y_10_tile = main.height / 10  #10 vezes o y do piso
        self.beats_time_type(main.song)  # função para processar os beats a partir do audio
        self.beat_trans()  # função para categorizar os beats em grave, agudo ou nada
        self.fuse_beat_aspects()  # função para combinar os aspectos dos beats

    def beat_spawn(self, beat_index): #cria o beat na tela
        self.beats[beat_index][3] = "running"  # atualiza o estado do beat para "running"
        self.screen.blit(self.beats[beat_index][2], self.beats[beat_index][4])  # desenha o beat na tela

    
    def beat_movement(self, beat):# função para movimentar um beat na tela
        self.temp_beat = beat # cria uma variavel que armazena o beat q sera mudado
        self.temp_beat[4] = self.temp_beat[4][0] - 1.41 * self.x_tile, self.temp_beat[4][1]  # atualiza a posição do beat
        self.screen.blit(self.temp_beat[2], self.temp_beat[4])  # desenha o beat na nova posição
        self.beats[self.beats.index(beat)] = self.temp_beat  # atualiza as informações do beat na lista

    
    def fuse_beat_aspects(self): #Função para combinar os aspectos dos beats 
        self.red_beat = pg.Surface((20 * self.y_tile, 20 * self.y_tile), pg.SRCALPHA)  # superficie para o circulo vermelho
        self.blue_beat = pg.Surface((20 * self.y_tile, 20 * self.y_tile), pg.SRCALPHA)  # superficie para o circulo azul
        pg.draw.circle(self.blue_beat, "blue", (self.y_10_tile, self.y_10_tile), self.y_10_tile)  # desenha o circulo azul
        pg.draw.circle(self.red_beat, "red", (self.y_10_tile, self.y_10_tile), self.y_10_tile)  # desenha o circulo vermelho
        pg.draw.circle(self.blue_beat, "black", (self.y_10_tile, self.y_10_tile), self.y_10_tile, 10)  # desenha o contorno preto no circulo azul
        pg.draw.circle(self.red_beat, "black", (self.y_10_tile, self.y_10_tile), self.y_10_tile, 10)  # desenha o contorno preto no circulo vermelho
        for i in range(len(self.beat_category)): #percorre todos os beats
            if self.beat_category[i] != None: #se for diferente de nada
                #a forma em que o beat está armazenado [tempo, categoria, superfície, estado, posição]
                #adiciona informações sobre o beat em forma de lista a lista de beats e muda a cor do beat de acordo com a frequencia
                self.beats.append([self.beat_times[i], self.beat_category[i], self.red_beat if self.beat_category[i] == "Bass" else self.blue_beat, "waiting", (self.main.width, self.y_tile * 13)]) 
                self.new_times.append(self.beat_times[i])# atualiza a lista de tempos dos beats
        self.beat_times = self.new_times #separa os beats que são agudo ou grave dos que são nada

    
    def beat_trans(self):# função para transformar as categorias dos beats (Treble, Bass ou None)
        for beat in self.frequencies:#percorre todas as frequencias dos beats
            if(beat <= 100):
                self.beat_category.append("Bass")  # categoria Bass(grave) para frequências baixas
            elif(beat >= 1000):
                self.beat_category.append("Treble")  # categoria Treble(agudo) para frequências altas
            else:
                self.beat_category.append(None)  # Nenhuma categoria para frequências intermediárias

   
    def beats_time_type(self, song):# função para processar os beats a partir do audio
        
        filepath = os.path.dirname(__file__) + "\songs_and_icons" + song# caminho do arquivo de audio
        
        y, sr = librosa.load(filepath)# carrega o audio como uma forma de onda `y` e armazena a taxa de amostragem como `sr`
        
        tempo, beat_frames = librosa.beat.beat_track(y=y, sr=sr)# obtem o tempo e os frames dos beats usando o beat tracker

        self.beat_times = librosa.frames_to_time(beat_frames, sr=sr)# converte os indices dos frames de beat em timestamps
        hop_length = 512

        for i in beat_frames:# para cada frame de beat, extrai as amostras de audio correspondentes
            beat_sample = y[i * hop_length:(i + 1) * hop_length] #cria uma lista com todos as amostras entre os dois tempos de frame
            fft = np.fft.fft(beat_sample)  # realiza a Transformada Rápida de Fourier (FFT) nas amostras de audio para obter as frequências.
            frequencies_fft = np.fft.fftfreq(len(fft), 1/sr) #obtem as frequências correspondentes a FFT.
            peak_frequency = frequencies_fft[np.argmax(np.abs(fft))] #identifica a frequência de pico nas amostras de áudio.
            self.frequencies.append(peak_frequency) #salva a maior frequencia

        # converte os tempos dos beats para uma lista de float arredondadas
        self.beat_times = self.beat_times.tolist()
        self.beat_times = clean_floats(self.beat_times)
        self.beat_times = [myround(item, 16.5) for item in self.beat_times]
