import pygame as pg
import json
import os
import random
from song_menu import InputBox
class Screens:
    def __init__(self,main):
        self.main = main #Recebe a classe principal
        self.screen = self.main.screen  #Recebe a tela da classe principal
        self.x_tile = self.main.width / 100 #Criando um "piso" (x do piso)
        self.y_tile = self.main.height / 100 #Criando um "piso" (y do piso)

        self.stats = pg.Surface((40 * self.x_tile , 50 * self.y_tile), pg.SRCALPHA) #Superfice onde vai ser exibidos os resultados da partida
        self.stats_background = pg.Surface((40 * self.x_tile , 50 * self.y_tile), pg.SRCALPHA) #Fundo da superfice onde vai ser exibidos os resultados da partida
        pg.draw.rect(self.stats_background,"purple", ((0,0),(40 * self.x_tile , 50 * self.y_tile)), border_radius = 50)#Desenhando um retangulo na superficie do fundo dos resultados
        self.stats_background.set_alpha(100) #Fazendo o fundo meio transparente

        self.backgrounds_points = ["\Menu Background 1.jpg","\Menu Background 2.jpg","\Menu Background 3.jpg","\Menu Background 4.jpg","\Menu Background 5.jpg","\Menu Background 6.jpg","\Menu Background 7.jpg"]#Listando todos os possiveis fundos de tela
        filepath = os.path.dirname(__file__) + "\images" #Pegando o caminho até o diretório onde fica armazenado os fundos
        self.background_points = pg.image.load(filepath + self.backgrounds_points[random.randrange(0,len(self.backgrounds_points))]).convert() #carregando um fundo aleatório  

        self.quit_point_screen = False #Controla se o usuario ja saiu da tela de resultados
        self.sequences = [0] #Armazena todas as sequencias
        self.points = 0 #Os pontos que o usuario conseguiu

        self.name_box = InputBox(self.screen, self.main.height, (self.x_tile * 50 - 15 * self.y_tile, self.main.height / 8 * 6), "Add your name") #Cria uma variavel da classe Inputbox que é uma caixa de texto
        self.name_box.box.blit(self.name_box.text_inicial_box,(8,self.name_box.box.get_rect().height / 2 - self.name_box.box.get_rect().height / 4))

        self.points_font = pg.font.SysFont('Valera Round',100, italic = True)#Fonte do ponto
        self.done_font = pg.font.SysFont('Valera Round',50, italic = True)#Fonte do texto pronto 
        self.done_button = pg.Surface((30 * self.y_tile,7 * self.y_tile))#Superfície do botão de pronto
        self.done_button.fill("#d8ebda")#Preenche o botão com uma cor
        self.done_rect = pg.Rect((self.main.width - 35 * self.y_tile, 88 * self.y_tile),(30 * self.y_tile,7 * self.y_tile))#Cria um retângulo na área onde o botão está
        pg.draw.rect(self.done_button,"black",(0,0,30 * self.y_tile,7 * self.y_tile),3)#Borda para o botão
        self.done_text = self.done_font.render("Done",True,"black")#Retângulo onde vai ficar o boão
        self.done_button.blit(self.done_text,((15* self.y_tile - self.done_text.get_rect().width / 2,7 * self.y_tile / 2 - self.done_text.get_rect().height / 2)))#Coloca texto na superfície do botão

        self.start_circle_radius = self.x_tile * 25#Raio do circulo de início

        self.font = pg.font.SysFont("Andy Pro Bold", 100)#Fonte para o "início" e fonte para o "carregando"
        self.start_text = self.font.render("Press Space", True, "white")#Carrega o texto
        self.loading_text = self.font.render("Loading...", True, "white")#Carrega o texto

    def loading_screen(self):#Tela de carregamento 

        self.screen.fill("black")#Preenche a tela com preto 
        self.screen.blit(self.loading_text,(self.x_tile * 50 - (self.loading_text.get_rect().width / 2), self.y_tile * 50 - (self.loading_text.get_rect().height / 2),),)#Coloca o texto de carregamento na tela
        pg.display.update()#Atualiza aa tela 
        pg.time.wait(250)#Espera 250 milissegundos

    def start_screen(self):#Desenha a tela inicial do jogo
        self.screen.fill("black")#Preenche a tela com preto 
        pg.draw.rect(self.screen, "white", [(0, self.y_tile * 33),(self.x_tile * 100, self.y_tile * 33)])#desenha um retângulo branco
        pg.draw.circle(self.screen, "black",(self.x_tile * 50, self.y_tile * 50),self.start_circle_radius)#desenha um circulo de preto 
        pg.draw.circle(self.screen,"white",(self.x_tile * 50, self.y_tile * 50) ,self.start_circle_radius,16)#coloca uma borda branca no circulo
        self.screen.blit(self.start_text,(self.x_tile * 50 - (self.start_text.get_rect().width / 2), self.y_tile * 50 - (self.start_text.get_rect().height / 2),))
    
    def point_screen(self):#Tela dos pontos
        self.points_text = self.points_font.render(str(self.points) + " Points!!!", True, "yellow")#Texto dos pontos acumulados
        self.max_sequence_text = self.points_font.render(str(max(self.sequences)) + " Streak!!!", True, "yellow")#Texto da maior sequência
        self.pressed_text = self.points_font.render(str(self.main.clicked_beats) + "X" , True, "green")#Texto da quantidade de pontos acertados
        self.missed_text = self.points_font.render(str(self.main.missed_beats) + "X", True, "red")#Texto da quantidade de pontos perdidos
        
        self.screen.blit(self.background_points,(0,0))#Apresenta o fundo da tela de pontos
        self.screen.blit(self.name_box.box,self.name_box.coordenates)#Apresenta a caixa para colocar o nome
            
        pg.draw.rect(self.stats,"dark blue", ((0,0),(40 * self.x_tile , 50 * self.y_tile)), 6, 50)#Desenha a borda do retângulo
        self.screen.blit(self.stats_background,(30 * self.x_tile, 5 * self.y_tile))#Apresenta o retângulo na tela
        self.stats.blit(self.pressed_text,((40 * self.x_tile) / 3 - self.pressed_text.get_rect().width / 2,(55 * self.y_tile) / 2 - self.pressed_text.get_rect().height / 2))#Apresenta o texto dos acertos
        self.stats.blit(self.missed_text,((80 * self.x_tile) / 3 - self.missed_text.get_rect().width / 2,(55 * self.y_tile) / 2 - self.missed_text.get_rect().height / 2))#Apresenta o texto dos erros 
        self.stats.blit(self.points_text,(20 * self.x_tile - (self.points_text.get_rect().width / 2) ,8 * self.y_tile - (self.points_text.get_rect().height / 2)))#Apresenta quantos pontos foram feitos
        self.stats.blit(self.max_sequence_text,(20 * self.x_tile - (self.max_sequence_text.get_rect().width / 2) ,42 * self.y_tile - (self.max_sequence_text.get_rect().height / 2)))#Apresenta a maior sequência
        
        self.screen.blit(self.stats,(30 * self.x_tile, 5 * self.y_tile))#Apresenta o retângulo com os valores na tela
        self.screen.blit(self.done_button,(self.x_tile * 100 - 35 * self.y_tile, 88 * self.y_tile))#Apresenta o botão de restart 
    
    def point_screen_update_box(self,event):  #atualiza a caixa de nome na tela e verifica se o usuario ja esá pronto
        if event.type == pg.MOUSEBUTTONDOWN: # verifica se o evento é um click do mouse
            mouse = pg.mouse.get_pos() #pega a posição do mouse
            if(self.name_box.rect.collidepoint(mouse)): #verifica se o click foi na caixa de texto
                done = False #muda a variavel done pra falso
                self.name_box.writing(event)  #função para escrever
                while not done: #enquanto o usuario não terminar de escrever
                    for event in pg.event.get(): #percorre todos os eventos
                        if event.type == pg.MOUSEBUTTONDOWN: done = True #se o usuario clickar 
                        self.name_box.writing(event) #função para escrever
                
            if(self.done_rect.collidepoint(mouse)): #se o usuario clickar no botão pronto
                with open("score_storage.json","r") as file: #le o arquivo json de pontos
                    self.scores = json.load(file) #carrega a lista do aquivo
                self.scores.append(f"{self.name_box.text} : {str(self.points)} -{self.main.song_name}" if self.name_box.text != "" else f"???? : {str(self.points)} -{self.main.song_name}") #adiciona o nome, os pontos e o nome da musica a lista de pontos
                with open("score_storage.json","w") as file: #abre o arquivo de pontos
                    json.dump(self.scores,file, indent = 2) #salva os pontos no arquvio
                
                self.quit_point_screen = True #acaba a tela de pontos
