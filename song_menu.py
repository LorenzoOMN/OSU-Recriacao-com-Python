import pygame as pg
import os
import json 
import random
from add_song_screen import Add_song

pg.init()

class InputBox: #classe responsavel por gerar uma caixa que recebe texto
    def __init__(self, screen, height, coordenates, text):
        self.screen = screen #recebe a tela
        self.y_tile = height / 100 #Criando um "piso" (y do piso)
        self.coordenates = coordenates #Coordenadas da caixa
        self.text_inicial = text #texto inicial que vai aparecer na caixa
        self.text = "" #Variavel str vazias para coloar o textos digitado
        self.font = pg.font.SysFont('Andy Pro Bold',25) #fonte do texto
        
        self.box = pg.Surface((30 * self.y_tile, 3 * self.y_tile)) #Superficie da caixa
        self.box.fill("white") #Colorir a superficie da caixa de branco
        self.rect = pg.Rect(coordenates, (30 * self.y_tile, 3 * self.y_tile)) #criar um retangulo na area onde a caixa está
        self.active = False #Salva se a caixa está selecionada
        
        self.border_normal = pg.Surface((30 * self.y_tile, 3 * self.y_tile), pg.SRCALPHA) #superficie que armazena a borda da caixa não selecionada
        pg.draw.rect(self.border_normal, "black", ((0,0),(30 * self.y_tile, 3 * self.y_tile)), 3) #borda da caixa não selecionada
        self.border_selected = pg.Surface((30 * self.y_tile, 3 * self.y_tile), pg.SRCALPHA) #superficie que armazena a #borda da caixa selecionada
        pg.draw.rect(self.border_selected, "green", ((0,0),(30 * self.y_tile, 3 * self.y_tile)), 3) #borda da caixa selecionada
        
        self.text_inicial_box = self.font.render(self.text_inicial, True, "#a8b8d0") #Superficie onde tá o texto inicial

        self.box.blit(self.border_normal,(0,0)) #Mostrando a borda da caixa não selecionada na caixa
        pg.display.flip() #Atualizando a tela
    
    def writing(self, event):
        if(event.type == pg.MOUSEBUTTONDOWN):#Ve se o evento é um click do mouse
            mouse = pg.mouse.get_pos() #Pega a posição do mouse
            if(self.rect.collidepoint(mouse)): # Ve se a posição do mouse collide com a caixa
                self.active = not self.active #Se collidir mudar o estado da caixa para o oposto
            else:
                self.active = False #Se não tiver na caixa deselecionar
        if(event.type == pg.KEYDOWN): #Ve se o evento for uma tecla
            if(self.active == True): #Ve se a caixa ta selecionada
                if (event.key == pg.K_BACKSPACE): #Ve se a tecla apertada é o backspace 
                    self.text = self.text[:-1] #se for apaga o ultimo caractere
                else:
                    self.text += event.unicode #se não for adiciona a ultima tecla apertada

        self.border = self.border_selected if self.active else self.border_normal #muda a cor da borda de acordo com o estado da caixa
        self.refresh()
    
    def refresh(self):
        self.text_inicial_box = self.font.render(self.text_inicial, True, "#a8b8d0") #superficie com o texto inicial
        self.text_box = self.font.render(self.text, True, 'black') #superficie com o texto escrito
        self.box.fill("white") #preenche a caixa de branco
        self.box.blit(self.text_box if self.active or len(self.text) > 0 else self.text_inicial_box,(8,self.box.get_rect().height / 2 - self.box.get_rect().height / 4)) #apresenta a caixa com o texto inicial se não tiver texto escrito, se tiver desenha a caixa com o texto escrito 
        self.box.blit(self.border,(0,0)) #desenha a borda na caixa
        self.screen.blit(self.box,self.coordenates) #apresenta a caixa na tela
        pg.display.flip() #atualiza a tela
                

class Song: #classe responsavel por criar a opção da musica
    def __init__(self, song_name, song_artist, song_icon, song_file, song_color,font_color, width, height): 
        self.song_font = pg.font.SysFont('Andy Pro Bold',30) #fonte da musica
        self.artist_font = pg.font.SysFont('Andy Pro Bold',18) #fonte do nome do artista
        self.x_tile = width / 100 #Criando um "piso" (x do piso)
        self.y_tile = height / 100 #Criando um "piso" (y do piso)
        self.song_name = song_name #recebe o nome da musica
        self.song_name_rect = self.song_font.render(song_name, True, font_color) #superficie com o nome da musica
        self.song_artist_rect = self.artist_font.render(song_artist, True, font_color) #superficie com o nome do artista
        self.song_rect_x = 36 * self.x_tile #largura da caixa de opção
        self.song_rect_y = 14 * self.y_tile #altura da caixa de opção
        self.song_name_rect_x = 16 * self.y_tile #posição do nome da musica (x)
        self.song_name_rect_y = 4 * self.y_tile #posição do nome da musica (y)
        self.song_artist_rect_x = 17 * self.y_tile #posição do nome do artista (x)
        self.song_artist_rect_y = 7 * self.y_tile #posição do nome do artista (y)
        self.filepath = os.path.dirname(__file__) + "\songs_and_icons" #caminho para a musica
        self.song_icon = pg.image.load(self.filepath + song_icon).convert() #carregando a imagem da musica
        self.song_file = song_file #arquivo da musica
        self.image = pg.transform.scale(self.song_icon, (self.song_rect_y,self.song_rect_y)) #redimensionando a imagem para caber no retangulo de opção
        self.option = pg.Surface((self.song_rect_x , self.song_rect_y)) #criando a superficie da opção
        self.option.fill(song_color) #preenchendo a opção com a cor da musica
        self.song_option()

    def song_option(self):
        self.option.blit(self.image,(0,0)) #Colocando a imagem na opção
        self.option.blit(self.song_name_rect,(self.song_name_rect_x,self.song_name_rect_y)) #Colocando o nome da musica na opção
        self.option.blit(self.song_artist_rect,(self.song_artist_rect_x,self.song_artist_rect_y)) #Colocando o nome do artista na opção

def add_song_button(y_tile): #Botão que fará o usuario adicionar uma musica
    side = 14 * y_tile #lado do quadrado
    button = pg.Surface((side,side), pg.SRCALPHA) #superficie do botão
    button.fill("#00FF00") #preenchendo o botão com verde
    pg.display.flip() #atualizando a tela
    return button #retornando o botão

def menu(screen,width,height):
    x_tile = width / 100 #Criando um "piso" (x do piso)
    y_tile = height / 100 #Criando um "piso" (y do piso)
    backgrounds = ["\Menu Background 1.jpg","\Menu Background 2.jpg","\Menu Background 3.jpg","\Menu Background 4.jpg","\Menu Background 5.jpg"] # lista de todos os fundos
    filepath = os.path.dirname(__file__) + "\images" #caminho até os fundos
    for item in backgrounds: #carregando todos os fundos da lista
        backgrounds[backgrounds.index(item)] = pg.image.load(filepath + item).convert() #carrega o fundo

    while True:
        scores_surface = pg.Surface((y_tile * 50, (height / 8) * 6), pg.SRCALPHA) #cria a superficie que vai mostrar o ranking
        with open("score_storage.json", "r") as file: #abre o arquivo dos pontos
            scores = json.load(file) #carrega todos os pontos
            sorted_scores = sorted(scores, key=lambda x: int(''.join(filter(str.isdigit, x))), reverse=True) #organiza os pontos em ordem crescente
            font = pg.font.SysFont('Andy Pro Bold',50) #fonte das letras
            counter = 0 #Contador de pontos colocados
            score_text = font.render("LeaderBoard", True, "white") # texto de ranking
            score_background = pg.Surface((score_text.get_rect().width + 2 * y_tile ,score_text.get_rect().height),pg.SRCALPHA) #fundo do texto de ranking
            pg.draw.rect(score_background,"yellow",(0,0,score_text.get_rect().width + 2 * y_tile,score_text.get_rect().height),border_radius=int(4 * y_tile)) #Retandulo com ponta redonda como fundo
            score_background.set_alpha(100) #faz o fundo meio transparente
            scores_surface.blit(score_background,(25 * y_tile - score_text.get_rect().width / 2 - y_tile, 2 * y_tile - score_text.get_rect().height / 2)) #coloca o fundo do ranking na superficie de pontos
            scores_surface.blit(score_text,(25 * y_tile - score_text.get_rect().width / 2, 2 * y_tile - score_text.get_rect().height / 2)) # coloca o texto do ranking na superficie de pontos

            for index, score in enumerate(sorted_scores): #apresenta os 12 maiores pontos 
                if index == 12: break #se a posição do ponto for igual a 12 quebra o loop
                scores_text = font.render(score, True, "white") #carrega o ponto
                score_background = pg.Surface((scores_text.get_rect().width + 2 * y_tile,scores_text.get_rect().height),pg.SRCALPHA) #carrega o fundo do ponto
                pg.draw.rect(score_background,"yellow",(0,0,scores_text.get_rect().width + 2 * y_tile,scores_text.get_rect().height),border_radius=int(4 * y_tile)) #Retandulo com ponta redonda como fundo
                score_background.set_alpha(100) #faz o fundo meio transparente
                counter += 1 #adiciona mais um para o contador
                scores_surface.blit(score_background,(25 * y_tile - scores_text.get_rect().width / 2 - y_tile, counter * 5 * y_tile - scores_text.get_rect().height / 2 + 8 * y_tile)) # coloca o fundo do ponto na superficie de pontos
                scores_surface.blit(scores_text,(25 * y_tile - scores_text.get_rect().width / 2, counter * 5 * y_tile - scores_text.get_rect().height / 2 + 8 * y_tile)) # coloca o ponto na superficie de pontos
        background = backgrounds[random.randrange(0,len(backgrounds))] #seleciona um fundo aleatorio
        screen.blit(background,(0,0)) #apresenta o fundo na tela
        clock = pg.time.Clock() #variavel para controlar fps
        with open("song_storage.json", "r") as file: #abre o arquivo com todas as musicas
            songs = json.load(file) #armazena o conteudo do arquivo

        loaded_songs = [] # lista para armazenar as musicas carregadas
        for item in songs: # Carrega todos os itens como itens da classe Song
            loaded_songs.append(Song(**item)) # Carrega cada musica como item da classe Song
        
        angle = 0 #angulo do botão
        scroll_y = 0 #modificador do scroll
        quit = True #regulador desse loop
        button = add_song_button(y_tile) #cria um botão para adicionar novas musicas
        font = pg.font.SysFont('Andy Pro Bold',30) #fonte
        button_text = font.render("Add a Song!", True, "#ee4b2b") # texto do botão

        while quit: #loop principal do menu de musica
            for event in pg.event.get(): #verifica todos os eventos na fila
                if event.type == pg.MOUSEBUTTONDOWN: #se for input do mouse
                    if event.button == 1: #se for click do botão esquerdo
                        mouse = pg.mouse.get_pos() #pega a posição do mouse
                        if(rect.collidepoint(mouse)): #ve se o mouse collide com o botão de adiciona musica
                            screen.blit(background,(0,0)) # apresenta o fundo na tela
                            song_name_box = InputBox(screen,height,(50 * x_tile - 40 * y_tile, 47 * y_tile),"Write the songs name") #cria uma caixa da variavel input box para o nome da musica
                            artist_name_box = InputBox(screen,height,(50 * x_tile + 10 * y_tile, 47 * y_tile),"Write the artists name") #cria uma caixa da variavel input box para o nome do artista
                            song_example = Add_song(screen,width,height,songs,song_name_box,artist_name_box) #menu para criar novas musicas
                            screen.blit(song_example.rect_box,song_example.color_rect_coordenates) # apresenta a caixa para escolher a cor do retangulo
                            screen.blit(song_example.font_box,song_example.color_font_coordenates) # apresenta a caixa para escolher a cor da fonte
                             
                            while not song_example.done_variable: #enquanto não clickar no botão done ou no exit
                                song_example.song_example_update() #atualiza a opção de acocordo com os valores dado pelos usuarios
                                screen.blit(song_example.option,((50 * x_tile - song_example.song_rect_x / 2, 10 * y_tile))) #apresenta a opção nova na tela
                                for event in pg.event.get(): #percorre todos os eventos
                                    song_example.click(event) #ve onde foi o click e faz a ação correspondente
                                    song_name_box.writing(event) #pega o texto e verifica se a caixa ta selecionada
                                    artist_name_box.writing(event) #pega o texto e verifica se a caixa ta selecionada

                            quit = False #reinicia essa função para carregar a nova musica adicionada ás opções

                        if (x_tile * 58 < mouse[0] < x_tile * 94):#ve se o x do mouse ta entre as pontas dos retangulos da opção
                            options_pos = [rect.option.get_rect() for rect in loaded_songs] #pega a posição de cada retangulo
                            for rect in range(len(options_pos)): #percorre todos as posições
                                rect_y_pos = options_pos[rect][1] + scroll_y + 10 * y_tile + 19 * rect  * y_tile #altera o y da opção de acordo com o scroll do mouse
                                if (rect_y_pos < mouse[1] < rect_y_pos + (14 * height) / 100): #verifica se o mouse está entre o ponto mais alto e o ponto mais baixo do retangulo
                                    return loaded_songs[rect].song_file, True,loaded_songs[rect].song_name #retorna os valores necessários para o resto do programa

                    elif event.button == 4: #se o scroll for para cima
                        scroll_y = min(scroll_y + 15, 0) #aumenta o y por 15, não permite o valor ir acima de 0
                        
                    elif event.button == 5: #se o scroll for para baixp
                        scroll_y = max(scroll_y - 15, -1 * len(loaded_songs) * 7 * y_tile) #diminui o y por 15, não permite o valor ir abaixo de 0
            
            screen.blit(background,(0,0)) # apresenta o fundo da tela
            screen.blit(scores_surface, (3 * x_tile  , 3 * y_tile)) #apresenta a superficie com o ranking
            
            for item in range(len(loaded_songs)): #percorre todas as opções e rotaciona o botão
                y_modifier = 10 * y_tile + item * 19 * y_tile #quanto o y muda de acordo com a posição da opção na lista
                screen.blit(loaded_songs[item].option, ((x_tile * 40 + (loaded_songs[item].song_rect_x / 2), scroll_y + y_modifier))) #atualiza a posição da opção na tela
                angle += 2 #aumenta o angulo em 2 graus
                rotated_button = pg.transform.rotate(button, angle) #rotaciona a superficie do botão
                rect = rotated_button.get_rect(center = (12 * x_tile - 4 * y_tile ,height - 12 * x_tile + 7 * y_tile)) #atualiza a posição da superficie do botão rotacionado
                screen.blit(rotated_button, (rect.x, rect.y)) #apresenta o botão rotacionado na tela
                screen.blit(button_text,(12 * x_tile - 4 * y_tile  - button_text.get_rect().width / 2,height - 12 * x_tile + 7 * y_tile - button_text.get_rect().height / 2)) #apresenta o texto do boão na tela
            
            pg.display.flip() #atualiza a tela
            clock.tick(60) #fps maximo é 60
        

#Make the scores a black outline with white text
#Make A text that says scores
#Add the song name to the score board