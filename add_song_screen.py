import pygame as pg
import os
import shutil
import json
from tkinter import filedialog
class Add_song: #classe responsavel pela tela de adicionar musica
    def __init__(self,screen,width,height,songs,song_name_box,artist_name_box):
        self.height = height #largura
        self.width = width #altura
        self.y_tile = height / 100 #Criando um "piso" (x do piso)
        self.x_tile = width / 100 #Criando um "piso" (y do piso)
        self.screen = screen #recebe a tela
        self.icon = self.song = None # valores da musica e imagem começam nulos
        self.songs = songs #todas as musicas em uma lista
        self.rect_color = "black" #cor do retangulo começa como preto
        self.font_color = "black" #cor da fonte começa como preto
        self.done_variable = False 
        self.song_name_box = song_name_box
        self.artist_name_box =  artist_name_box

        self.song_font = pg.font.SysFont('Andy Pro Bold',30) #fonte da musica
        self.artist_font = pg.font.SysFont('Andy Pro Bold',18) #fonte do artista
        self.font = pg.font.SysFont('Andy Pro Bold',25) #fonte
        self.song_rect_x = 36 * self.x_tile #largura da caixa de opção
        self.song_rect_y = 14 * self.y_tile #altura da caixa de opção
        self.song_name_rect_x = 16 * self.y_tile #posição do nome da musica (x)
        self.song_name_rect_y = 4 * self.y_tile #posição do nome da musica (y)
        self.song_artist_rect_x = 17 * self.y_tile #posição do nome do artista (x)
        self.song_artist_rect_y = 7 * self.y_tile #posição do nome do artista (y)
        self.option = pg.Surface((self.song_rect_x , self.song_rect_y)) #superficie da opção

        self.filepath = os.path.dirname(__file__) + "\images\Color Palette.jpg" #caminho  para a imagemde cores
        self.color_image = pg.image.load(self.filepath).convert() #carrega a imagem de cores
        self.rect_image_color = pg.Rect((width / 2 + 10 * self.y_tile, height / 2 + 8  * self.y_tile ),(self.rect_width,self.rect_width / 1.55)) #cria um retangulo na area onde a imagem está
        self.rect_image_font = pg.Rect((width / 2 - 40 * self.y_tile, height / 2 + 8  * self.y_tile ),(self.rect_width,self.rect_width / 1.55)) #cria um retangulo na area onde a imagem está
        self.color_image = pg.transform.scale(self.color_image,(self.rect_width,self.rect_width / 1.55)) #redimensiona a imagem 
        self.color_image_border = pg.Surface(self.color_image.get_size(), pg.SRCALPHA) #superficie da borda para a imagem
        pg.draw.rect(self.color_image_border, "black", ((0,0),self.color_image.get_size()), 3) # borda para a imagem
        self.border = pg.Surface((30 * self.y_tile, 3 * self.y_tile), pg.SRCALPHA) #superficie da borda para a caixa de texto
        pg.draw.rect(self.border, "black", ((0,0),(30 * self.y_tile, 3 * self.y_tile)), 3) #borda para a caixa de texto

        #chamando cada função para ter um valor inicial
        self.song_example_update() #atualiza a opção de acocordo com os valores dado pelos usuarios
        self.color_rect() #caixa com texto de cor do retangulo
        self.color_font() #caixa com texto de cor ad fonte
        self.icon_input() #botão para adicionar imagem
        self.song_input() #botão para adicionar musica
        self.done() #botão de pronto
        self.exit() #sair da tela

        self.color_image.blit(self.color_image_border,(0,0)) #colocando a borda na imagem de cor
        self.screen.blit(self.color_image, (width / 2 + 10 * self.y_tile, height / 2 + 8  * self.y_tile ) ) #apresenta a imagem de cor na tela
        self.screen.blit(self.color_image, (width / 2 - 40 * self.y_tile, height / 2 + 8  * self.y_tile ) ) #apresenta a imagem de cor na tela

    def song_example_update(self): #atualiza a opção de acocordo com os valores dado pelos usuarios
        self.song_name_rect = self.song_font.render(self.song_name_box.text, True, self.font_color)  #retangulo onde vai ficar o nome do artista
        self.song_artist_rect = self.artist_font.render(self.artist_name_box.text, True, self.font_color) #retangulo onde vai ficar o nome do artista
        self.option.fill(self.rect_color) #preenche a opção com a cor dada
        if(self.icon != None): self.option.blit(self.image,(0,0)) #se tiver uma imagem apresenta a imagem na opção
        self.option.blit(self.song_name_rect,(self.song_name_rect_x,self.song_name_rect_y)) # apresenta o nome da musica
        self.option.blit(self.song_artist_rect,(self.song_artist_rect_x,self.song_artist_rect_y)) # apresenta o nome do artista
    
    def color_rect(self): #Caixa com texto para a cor do retangulo da opção
        self.rect_box = pg.Surface((30 * self.y_tile, 3 * self.y_tile)) #superficie da caixa
        self.rect_box.fill("white") #preenche a caixa de branco
        self.text_box = self.font.render("Pick the color for the rectangle", True, 'black') #texto da caixa
        self.rect_box.blit(self.text_box,(8,self.rect_box.get_rect().height / 2 - self.rect_box.get_rect().height / 4)) #apresenta o texto na caixa
        self.rect_box.blit(self.border,(0,0))# apresenta uma borda para a caixa
        
    def color_font(self): #Caixa com texto para a cor da fonte da opção
        self.font_box = pg.Surface((30 * self.y_tile, 3 * self.y_tile)) #superficie da caixa
        self.font_box.fill("white") #preenche a caixa de branco
        self.text_box = self.font.render("Pick the color for the font", True, 'black') #texto da caixa
        self.font_box.blit(self.text_box,(8,self.font_box.get_rect().height / 2 - self.font_box.get_rect().height / 4)) #apresenta o texto na caixa
        self.font_box.blit(self.border,(0,0)) #apresenta uma borda para a caixa
    
    def icon_input(self): #botão para adicionar a imagem
        self.icon_button = pg.Surface((3 * self.x_tile,3 * self.y_tile)) #superficie do botão
        self.icon_text = self.font.render("Icon", True, "black") #texto do botão
        self.icon_button.fill("white") #preenche o botão de branco
        pg.draw.rect(self.icon_button, "black" ,(0,0,3 * self.x_tile,3 * self.y_tile),3) #borda do botão
        self.icon_button_rect = pg.Rect((self.x_tile * 50 - (self.icon_text.get_rect().width / 2) ,55 * self.y_tile - self.icon_text.get_rect().height / 2 ,3 * self.x_tile, 3 * self.y_tile)) #retangulo do botão
        self.screen.blit(self.icon_button,(self.x_tile * 50 - self.icon_button.get_width() / 2, 55 * self.y_tile - self.icon_button.get_height() / 2))#apresenta a caixa do botão na tela
        self.screen.blit(self.icon_text,(self.x_tile * 50 - self.icon_text.get_rect().width / 2 ,55 * self.y_tile - self.icon_text.get_rect().height / 2)) #apresenta o texto do botão na tela
    
    def song_input(self): #botão para adicionar a musica
        self.song_button = pg.Surface((3 * self.x_tile,3 * self.y_tile)) #superficie do botão
        self.song_text = self.font.render("Song", True, "black") #texto do botão
        self.song_button.fill("white") #preenche o botão de branco
        pg.draw.rect(self.song_button, "black" ,(0,0,3 * self.x_tile,3 * self.y_tile),3) #borda do botão
        self.song_button_rect = pg.Rect((self.x_tile * 50 - self.song_text.get_rect().width / 2 , 59 * self.y_tile - self.song_text.get_rect().height / 2 ,3 * self.x_tile,3 * self.y_tile))#retangulo do botão
        self.screen.blit(self.song_button,(self.x_tile * 50 - self.song_button.get_width() / 2, 59 * self.y_tile - self.song_button.get_height() / 2 )) #apresenta a caixa do botão na tela
        self.screen.blit(self.song_text,(self.x_tile * 50 - self.song_text.get_rect().width / 2 , 59 * self.y_tile - self.song_text.get_rect().height / 2)) #apresenta o texto do botão na tela
    
       
    def click (self,event): #verifica se algo foi clickado e age de acordo
        if(event.type == pg.MOUSEBUTTONDOWN):#verifica se o evento é um botão do mouse
            mouse = pg.mouse.get_pos() #pega a posição do mouse
            if(self.rect_image_color.collidepoint(mouse)): #verifica se o mouse estava em cima da imagem da cor do retangulo
                self.rect_color = pg.Surface.get_at(self.screen,mouse) #se estiver pega a cor da coordenada o mouse esta

            elif(self.rect_image_font.collidepoint(mouse)): #verifica se o mouse estava em cima da imagem da cor da fonte
                self.font_color = pg.Surface.get_at(self.screen,mouse) #se estiver pega a cor da coordenada o mouse esta

            elif(self.icon_button_rect.collidepoint(mouse)): #verifica se o mouse estava em cima do botão de adicionar uma imagem
                self.receive_file() #recebe o arquivo da imagem
                self.icon = self.file_name ##define a imagem recebida como imagem da musica
                self.image = pg.image.load(self.destination_directory + self.icon).convert() #carrega a imagem
                self.image =  pg.transform.scale(self.image, (self.song_rect_y,self.song_rect_y)) #redimensiona a imagem

            elif(self.song_button_rect.collidepoint(mouse)): #verifica se o mouse estava em cima do botão de adicionar uma musica
                self.receive_file() #recebe o arquivo da musica
                self.song = self.file_name #define a musica recebida como a musica da opção
                
            elif(self.done_rect.collidepoint(mouse)): #verifica se o mouse estava em cima do botão de pronto
                self.done_button.fill("#00FF00") #colore o botão de verde
                self.done_button.blit(self.done_text,(30 * self.y_tile / 2  - (self.done_text.get_rect().width / 2), (7 * self.y_tile) / 2 - (self.done_text.get_rect().height / 2))) #apresenta o texto "Done" em cima do botão
                self.screen.blit(self.done_button,(self.width - 35 * self.y_tile, 88 * self.y_tile)) #apresenta o botão na tela
                pg.display.flip() #atualiza a tela
                self.new_song() #converte todos os dados para um dicionario para ser salvo
                self.done_variable = True #termina o loop
            
            elif(self.exit_rect.collidepoint(mouse)): #verifica se o mouse estava em cima do botão de sair
                self.done_variable = True #termina o loop

    def receive_file(self): #função para receber arquivo
        image = filedialog.askopenfilename()# função do tkinter que abre uma tela do explorador de arquivos para selecionar o arquivo
        filepath, ext= os.path.splitext(image) #separa o arquivo da extensão 
        file = filepath.split("/") #separa o nome do arquivo do caminho
        self.file_name = "\\" + file[len(file) - 1] + ext #cria o nome do arquivo com a extensão
        self.destination_directory = os.path.dirname(__file__) + "\songs_and_icons" #o diretório onde ele ficará salvo
        try: shutil.copy(image, self.destination_directory) #copia o arquivo do lugar original para o diretório do jogo
        except: pass #se o arquivo ja existir não copia

    def done(self): #botão de pronto
        self.done_button = pg.Surface((30 * self.y_tile,7 * self.y_tile)) #superficie do botão
        self.done_button.fill("#d8ebda") #preenche p botão com azul meio cinza
        self.done_rect = pg.Rect((self.width - 35 * self.y_tile, 88 * self.y_tile,30 * self.y_tile,7 * self.y_tile)) #retangulo da posição do botão
        pg.draw.rect(self.done_button,"black",(0,0, 30 * self.y_tile,7 * self.y_tile),3) #desenha uma borda para o botão
        self.done_text = self.song_font.render("Done",True,"black") #texto do botão
        self.done_button.blit(self.done_text,(15 * self.y_tile  - self.done_text.get_rect().width / 2, 7 * self.y_tile / 2 - self.done_text.get_rect().height / 2)) # coloca o texto no botão
        self.screen.blit(self.done_button,(self.width - 35 * self.y_tile, 88 * self.y_tile)) # apresenta o botão na tela

    def exit(self): #botão de sair
        self.exit_button = pg.Surface((30 * self.y_tile,7 * self.y_tile)) #superficie do botão
        self.exit_button.fill("#d8ebda")  #preenche p botão com azul meio cinza
        self.exit_rect = pg.Rect((35 * self.y_tile - self.exit_button.get_rect().width, 88 * self.y_tile),(30 * self.y_tile,7 * self.y_tile)) #retangulo da posição do botão
        pg.draw.rect(self.exit_button,"black",(0,0,30 * self.y_tile,7 * self.y_tile),3) #desenha uma borda para o botão
        self.exit_text = self.song_font.render("Exit",True,"black") #texto do botão
        self.exit_button.blit(self.exit_text,(15 * self.y_tile  - (self.done_text.get_rect().width / 2), (7 * self.y_tile) / 2 - (self.done_text.get_rect().height / 2)))  # coloca o texto no botão
        self.screen.blit(self.exit_button,(35 * self.y_tile - self.exit_button.get_rect().width, 88 * self.y_tile)) # apresenta o botão na tela
    
    def new_song(self): # cria do dicionário com os dados da musica
            new_song = {
                "song_name": self.song_name_box.text, #nome da musica
                "song_artist": self.artist_name_box.text, #nome do artista
                "song_icon": self.icon, #nome do arquivo da imagem
                "song_file": self.song, #nome do arquivo da musica
                "song_color": (self.rect_color[0],self.rect_color[1],self.rect_color[2]), #cor do retangulo
                "font_color": (self.font_color[0],self.font_color[1],self.font_color[2]), #cor da fonte
                "width": self.width, #largura da tela
                "height": self.height #altura da tela
            }

            self.songs.append(new_song) #acrescenta a musica a lista das musicas

            # Save the updated list of songs to the json file
            with open("song_storage.json", "w") as file: #abre o arquivo onde estão todas as musica
                json.dump(self.songs, file, indent=4) #salva a lista de musicas no arquivo
            