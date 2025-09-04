import pygame as pg
import os
import shutil
import json 
import random
from tkinter import filedialog
from colors import grey, black, white, soft_red, tropical_green

pg.init()
    

class InputBox:
    def __init__(self, screen, width, height, coordenates, text):
        self.screen = screen
        self.height = height
        self.width = width
        self.coordenates = coordenates
        self.text_inicial = text
        self.text = ""
        self.nome = ""
        self.font = pg.font.SysFont('Andy Pro Bold',25)
        
        self.box = pg.Surface(((30 * self.height) / 100, (3 * self.height) / 100))
        self.box.fill("white")
        self.rect = pg.Rect(coordenates, ((30 * self.height) / 100, (3 * self.height) / 100))
        self.active = False
        
        self.border_normal = pg.Surface(((30 * self.height) / 100, (3 * self.height) / 100), pg.SRCALPHA)
        pg.draw.rect(self.border_normal, "black", ((0,0),((30 * self.height) / 100, (3 * self.height) / 100)), 3)
        self.border_selected = pg.Surface(((30 * self.height) / 100, (3 * self.height) / 100), pg.SRCALPHA)
        pg.draw.rect(self.border_selected, "green", ((0,0),((30 * self.height) / 100, (3 * self.height) / 100)), 3)
        
        self.text_inicial_box = self.font.render(self.text_inicial, True, grey)

        self.box.blit(self.border_normal,(0,0))
        pg.display.flip()
    
    def writing(self, event):
        if(event.type == pg.MOUSEBUTTONDOWN):#Checks if the user clicked on thebox, if he did it  will select  it and he can write the text, if he clicked out of if he will exit the box
            mouse = pg.mouse.get_pos()
            if(self.rect.collidepoint(mouse)):
                self.active = not self.active
            else:
                self.active = False
        if(event.type == pg.KEYDOWN):
            if(self.active == True):
                if (event.key == pg.K_BACKSPACE):
                    self.text = self.text[:-1]
                else:
                    self.text += event.unicode
                # Re-render the text.
        self.border = self.border_selected if self.active else self.border_normal
        self.refresh()
    
    def refresh(self):
        self.text_inicial_box = self.font.render(self.text_inicial, True, grey)
        self.text_box = self.font.render(self.text, True, 'black')
        self.box.fill("white")
        self.box.blit(self.text_box if self.active or len(self.text) > 0 else self.text_inicial_box,(8,self.box.get_rect().height / 2 - self.box.get_rect().height / 4))
        self.box.blit(self.border,(0,0))
        self.screen.blit(self.box,self.coordenates)   
        pg.display.flip()
                

class Song:
    def __init__(self, song_name, song_artist, song_icon, song_file, song_color,font_color, width, height): #Add the audio file after to start the song
        self.song_font = pg.font.SysFont('Andy Pro Bold',30)
        self.artist_font = pg.font.SysFont('Andy Pro Bold',18)
        self.song_name = song_name
        self.song_name_rect = self.song_font.render(song_name, True, font_color) 
        self.song_artist_rect = self.artist_font.render(song_artist, True, font_color) 
        self.song_rect_x = (36 * width) / 100 #width
        self.song_rect_y = (14 * height) / 100 #height
        self.song_name_rect_x = (16 * height) / 100 #width
        self.song_name_rect_y = (4 * height) / 100 #height
        self.song_artist_rect_x = (17 * height) / 100 #width
        self.song_artist_rect_y = (7 * height) / 100 #height
        self.filepath = os.path.dirname(__file__) + "\songs_and_icons"
        self.song_icon = pg.image.load(self.filepath + song_icon).convert()
        self.song_file = song_file
        self.image = pg.transform.scale(self.song_icon, (self.song_rect_y,self.song_rect_y))
        self.option = pg.Surface((self.song_rect_x , self.song_rect_y))
        self.option.fill(song_color)
        self.song_option()

    def song_option(self):
        self.option.blit(self.image,(0,0))
        self.option.blit(self.song_name_rect,(self.song_name_rect_x,self.song_name_rect_y))
        self.option.blit(self.song_artist_rect,(self.song_artist_rect_x,self.song_artist_rect_y))  

class Add_song:
    def __init__(self,screen,width,height,songs,song_name_box,artist_name_box):
        self.width = width #General variables needed
        self.height = height
        self.screen = screen
        self.icon = None
        self.song = None
        self.songs = songs
        self.rect_color = (0,0,0)
        self.font_color = (0,0,0)
        self.rect_width = 30 * self.height / 100
        self.done_variable = False
        self.song_name_box = song_name_box
        self.artist_name_box =  artist_name_box

        self.song_font = pg.font.SysFont('Andy Pro Bold',30) #Example song 
        self.artist_font = pg.font.SysFont('Andy Pro Bold',18)
        self.font = pg.font.SysFont('Andy Pro Bold',25)
        self.song_rect_x = (36 * self.width) / 100 #self.width
        self.song_rect_y = (14 * self.height) / 100 #self.height
        self.song_name_rect_x = (16 * self.height) / 100 #width
        self.song_name_rect_y = (4 * self.height) / 100 #self.height
        self.song_artist_rect_x = (17 * self.height) / 100 #width
        self.song_artist_rect_y = (7 * self.height) / 100 #self.height
        self.color_rect_coordenates = (width / 2 + (10 * height) / 100, height / 2 + (4 * height) / 100)
        self.color_font_coordenates = (width / 2 - (40 * height) / 100, height / 2 + (4 * height) / 100)
        self.option = pg.Surface((self.song_rect_x , self.song_rect_y))

        self.filepath = os.path.dirname(__file__) + "\images\Color Palette.jpg" #Images and files being manipulated
        self.color_image = pg.image.load(self.filepath).convert()
        self.rect_image_color = pg.Rect((width / 2 + (10 * height) / 100, height / 2 + (8  * height) / 100 ),(self.rect_width,self.rect_width / 1.55))
        self.rect_image_font = pg.Rect((width / 2 - (40 * height) / 100, height / 2 + (8  * height) / 100 ),(self.rect_width,self.rect_width / 1.55))
        self.color_image = pg.transform.scale(self.color_image,(self.rect_width,self.rect_width / 1.55))
        self.color_image_border = pg.Surface(self.color_image.get_size(), pg.SRCALPHA)
        pg.draw.rect(self.color_image_border, "black", ((0,0),self.color_image.get_size()), 3)
        self.border = pg.Surface(((30 * self.height) / 100, (3 * self.height) / 100), pg.SRCALPHA)
        pg.draw.rect(self.border, "black", ((0,0),((30 * self.height) / 100, (3 * self.height) / 100)), 3)

        self.song_example_update() #Calling each function to draw something on the screen as a starting value
        self.color_rect()
        self.color_font()
        self.icon_input()
        self.song_input()
        self.done()
        self.exit()

        self.color_image.blit(self.color_image_border,(0,0)) #Drawing
        self.screen.blit(self.color_image, (width / 2 + (10 * height) / 100, height / 2 + (8  * height) / 100 ) )
        self.screen.blit(self.color_image, (width / 2 - (40 * height) / 100, height / 2 + (8  * height) / 100 ) )

    def song_example_update(self): #Updates the rect according to the way the user edited it
        self.song_name_rect = self.song_font.render(self.song_name_box.text, True, self.font_color) 
        self.song_artist_rect = self.artist_font.render(self.artist_name_box.text, True, self.font_color) 
        self.option.fill(self.rect_color)
        if(self.icon != None): self.option.blit(self.image,(0,0))
        self.option.blit(self.song_name_rect,(self.song_name_rect_x,self.song_name_rect_y))
        self.option.blit(self.song_artist_rect,(self.song_artist_rect_x,self.song_artist_rect_y))
    
    def color_rect(self): #Text box for the color rectangle
        self.rect_box = pg.Surface((self.rect_width, (3 * self.height) / 100))
        self.rect_box.fill("white")
        self.text_color_rect = "Pick the color for the rectangle"
        self.text_box = self.font.render(self.text_color_rect, True, 'black')
        self.rect_box.blit(self.text_box,(8,self.rect_box.get_rect().height / 2 - self.rect_box.get_rect().height / 4))
        self.rect_box.blit(self.border,(0,0))# base is 1,55 times bigger than the hight (color pallet image)
        
    def color_font(self): #Text box for the font color rectangle
        self.font_box = pg.Surface(((30 * self.height) / 100, (3 * self.height) / 100))
        self.font_box.fill("white")
        self.text_color_font = "Pick the color for the font"
        self.text_box = self.font.render(self.text_color_font, True, 'black')
        self.font_box.blit(self.text_box,(8,self.font_box.get_rect().height / 2 - self.font_box.get_rect().height / 4))
        self.font_box.blit(self.border,(0,0))
    
    def click (self,event): #Used to check if any of the items got pressed and act accordingly
        if(event.type == pg.MOUSEBUTTONDOWN):#Checks if the user clicked on the box, if he did it  will select  it and he can write the text, if he clicked out of if he will exit the box
            mouse = pg.mouse.get_pos()
            if(self.rect_image_color.collidepoint(mouse)): 
                self.rect_color = pg.Surface.get_at(self.screen,mouse)

            elif(self.rect_image_font.collidepoint(mouse)):
                self.font_color = pg.Surface.get_at(self.screen,mouse)

            elif(self.icon_button_rect.collidepoint(mouse)):
                self.receive_file()
                self.icon = self.file_name
                self.image = pg.image.load(self.destination_directory + self.icon).convert()
                self.image =  pg.transform.scale(self.image, (self.song_rect_y,self.song_rect_y))

            elif(self.song_button_rect.collidepoint(mouse)):
                self.receive_file()
                self.song = self.file_name
                
            elif(self.done_rect.collidepoint(mouse)):
                self.done_button.fill(tropical_green)
                self.done_button.blit(self.done_text,(((30 * self.height) / 100) / 2  - (self.done_text.get_rect().width / 2), ((7 * self.height) / 100) / 2 - (self.done_text.get_rect().height / 2)))
                self.screen.blit(self.done_button,(self.width - (35 * self.height) / 100, self.height - (12 * self.height) / 100))
                pg.display.flip()
                self.new_song()
                self.done_variable = True
            
            elif(self.exit_rect.collidepoint(mouse)):
                self.done_variable = True

    
    def icon_input(self): 
        self.icon_button = pg.Surface(((3 * self.width) / 100,(3 * self.height) / 100))
        self.icon_text = self.font.render("Icon", True, black)
        self.icon_button.fill(white)
        pg.draw.rect(self.icon_button, black ,(0,0,(3 * self.width) / 100,(3 * self.height) / 100),3) #border
        self.icon_button_rect = pg.Rect((self.width / 2 - (self.icon_text.get_rect().width / 2) ,self.height / 2 - (self.icon_text.get_rect().height / 2) + (5 * self.height) / 100,(3 * self.width) / 100,(3 * self.height) / 100))
        self.screen.blit(self.icon_button,(self.width / 2 - self.icon_button.get_width() /2, self.height/2 - self.icon_button.get_height() /2 + (5 * self.height) / 100))
        self.screen.blit(self.icon_text,(self.width / 2 - (self.icon_text.get_rect().width / 2) ,self.height / 2 - (self.icon_text.get_rect().height / 2) + (5 * self.height) / 100))
    
    def song_input(self): 
        self.song_button = pg.Surface(((3 * self.width) / 100,(3 * self.height) / 100))
        self.song_text = self.font.render("Song", True, black)
        self.song_button.fill(white)
        pg.draw.rect(self.song_button, black ,(0,0,(3 * self.width) / 100,(3 * self.height) / 100),3) #border
        self.song_button_rect = pg.Rect((self.width / 2 - (self.song_text.get_rect().width / 2) ,self.height / 2 - (self.song_text.get_rect().height / 2) + (9 * self.height) / 100 ,(3 * self.width) / 100,(3 * self.height) / 100))
        self.screen.blit(self.song_button,(self.width / 2 - self.song_button.get_width() /2, self.height/2 - self.song_button.get_height() /2 + (9 * self.height) / 100 ))
        self.screen.blit(self.song_text,(self.width / 2 - (self.song_text.get_rect().width / 2) ,self.height / 2 - (self.song_text.get_rect().height / 2) + (9 * self.height) / 100))
       
    def receive_file(self):
        image = filedialog.askopenfilename()# Prompt the user to select an image.
        filepath, ext= os.path.splitext(image)
        file = filepath.split("/")
        self.file_name = "\\" + file[len(file) - 1] + ext
        self.destination_directory = os.path.dirname(__file__) + "\songs_and_icons"
        try: shutil.copy(image, self.destination_directory)
        except: print("File already exists")
        else: shutil.copy(image, self.destination_directory)

    def done(self): #working
        self.done_button = pg.Surface(((30 * self.height) / 100,(7 * self.height) / 100))
        self.done_button.fill("#d8ebda")
        self.done_rect = pg.Rect((self.width - (35 * self.height) / 100, self.height - (12 * self.height) / 100),((30 * self.height) / 100,(7 * self.height) / 100))
        pg.draw.rect(self.done_button,"black",(0,0,(30 * self.height) / 100,(7 * self.height) / 100),3)
        self.done_text = self.song_font.render("Done",True,"black")
        self.done_button.blit(self.done_text,(((30 * self.height) / 100) / 2  - (self.done_text.get_rect().width / 2), ((7 * self.height) / 100) / 2 - (self.done_text.get_rect().height / 2))) 
        self.screen.blit(self.done_button,(self.width - (35 * self.height) / 100, self.height - (12 * self.height) / 100))

    def exit(self): #working
        self.exit_button = pg.Surface(((30 * self.height) / 100,(7 * self.height) / 100))
        self.exit_button.fill("#d8ebda")
        self.exit_rect = pg.Rect(((35 * self.height) / 100 - self.exit_button.get_rect().width, self.height - (12 * self.height) / 100),((30 * self.height) / 100,(7 * self.height) / 100))
        pg.draw.rect(self.exit_button,"black",(0,0,(30 * self.height) / 100,(7 * self.height) / 100),3)
        self.exit_text = self.song_font.render("Exit",True,"black")
        self.exit_button.blit(self.exit_text,(((30 * self.height) / 100) / 2  - (self.done_text.get_rect().width / 2), ((7 * self.height) / 100) / 2 - (self.done_text.get_rect().height / 2))) 
        self.screen.blit(self.exit_button,((35 * self.height) / 100 - self.exit_button.get_rect().width, self.height - (12 * self.height) / 100))
    
    def new_song(self):
            new_song = {
                "song_name": self.song_name_box.text,
                "song_artist": self.artist_name_box.text,
                "song_icon": self.icon,
                "song_file": self.song, 
                "song_color": (self.rect_color[0],self.rect_color[1],self.rect_color[2]),
                "font_color": (self.font_color[0],self.font_color[1],self.font_color[2]),
                "width": self.width,
                "height": self.height
            }

            # # Append the new song to the list of songs
            self.songs.append(new_song)

            # Save the updated list of songs to the json file
            with open("song_storage.json", "w") as file:
                json.dump(self.songs, file, indent=4)
            


def add_song_button(height):
    side = (14 * height) / 100
    button = pg.Surface((side,side), pg.SRCALPHA)#"Box"
    button.fill(tropical_green)
    pg.display.flip()
    return button

def menu(screen,width,height):
    
    backgrounds = ["\Menu Background 1.jpg","\Menu Background 2.jpg","\Menu Background 3.jpg","\Menu Background 4.jpg","\Menu Background 5.jpg"]
    filepath = os.path.dirname(__file__) + "\images"
    for item in backgrounds:
        backgrounds[backgrounds.index(item)] = pg.image.load(filepath + item).convert()

    while True:
        scores_surface = pg.Surface(((50 * height) / 100, (height / 8) * 6), pg.SRCALPHA)
        with open("score_storage.json", "r") as file:
            scores = json.load(file)
            sorted_scores = sorted(scores, key=lambda x: int(''.join(filter(str.isdigit, x))), reverse=True)#Make it appear on the screen
            font = pg.font.SysFont('Andy Pro Bold',50)
            counter = 0
            score_text = font.render("LeaderBoard", True, "white")
            score_background = pg.Surface((score_text.get_rect().width + (2 * height) / 100 ,score_text.get_rect().height),pg.SRCALPHA)
            pg.draw.rect(score_background,"yellow",(0,0,score_text.get_rect().width + (2 * height) / 100,score_text.get_rect().height),border_radius=int((4 * height) / 100))
            score_background.set_alpha(100)
            scores_surface.blit(score_background,((25 * height) / 100 - score_text.get_rect().width / 2 - (1 * height) / 100, (2 * height) / 100 - score_text.get_rect().height / 2))
            scores_surface.blit(score_text,((25 * height) / 100 - score_text.get_rect().width / 2, (2 * height) / 100 - score_text.get_rect().height / 2))

            for index, score in enumerate(sorted_scores):
                print(index," : ",score)
                if index >= 12: break
                scores_text = font.render(score, True, "white")
                score_background = pg.Surface((scores_text.get_rect().width + (2 * height) / 100,scores_text.get_rect().height),pg.SRCALPHA)
                pg.draw.rect(score_background,"yellow",(0,0,scores_text.get_rect().width + (2 * height) / 100,scores_text.get_rect().height),border_radius=int((4 * height) / 100))
                score_background.set_alpha(100)
                counter += 1
                scores_surface.blit(score_background,((25 * height) / 100 - scores_text.get_rect().width / 2 - (1 * height) / 100, counter * (5 * height) / 100 - scores_text.get_rect().height / 2 + (8 * height) / 100))
                scores_surface.blit(scores_text,((25 * height) / 100 - scores_text.get_rect().width / 2, counter * (5 * height) / 100 - scores_text.get_rect().height / 2 + (8 * height) / 100))
        
        background = backgrounds[random.randrange(0,len(backgrounds))]
        screen.blit(background,(0,0))
        clock = pg.time.Clock()
        with open("song_storage.json", "r") as file:
            songs = json.load(file)

        loaded_songs = []
        for item in songs:
            loaded_songs.append(Song(**item))
        
        angle = 0
        scroll_y = 0
        quit = True
        button = add_song_button(height)
        font = pg.font.SysFont('Andy Pro Bold',30)
        font = font.render("Add a Song!", True, soft_red)

        while quit:
            for event in pg.event.get():
                if event.type == pg.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        mouse = pg.mouse.get_pos()
                        if(rect.collidepoint(mouse)):

                            screen.blit(background,(0,0))
                            song_name_box = InputBox(screen,width,height,(width / 2 - (40 * height) / 100, height / 2 - (3 * height) / 100),"Write the songs name")
                            artist_name_box = InputBox(screen,width,height,(width / 2 + (10 * height) / 100, height / 2 - (3 * height) / 100),"Write the artists name")
                            song_example = Add_song(screen,width,height,songs,song_name_box,artist_name_box) #add the image and color picker for the menu
                            screen.blit(song_example.rect_box,song_example.color_rect_coordenates)   
                            screen.blit(song_example.font_box,song_example.color_font_coordenates)
                             
                            while not song_example.done_variable: 
                                song_example.song_example_update() 
                                screen.blit(song_example.option,(((width / 2) - (song_example.song_rect_x / 2), (10 * height) / 100))) #Blit the updated surface onto the screen
                                for event in pg.event.get():
                                    song_example.click(event)
                                    song_name_box.writing(event)
                                    artist_name_box.writing(event)

                            quit = False

                        if ((width / 2) + (8 * width) / 100  < mouse[0] < (width / 2) + ((36 * width) / 100) + (8 * width) ):#checks if the mouse is in the x axys od the rects
                            options_pos = [rect.option.get_rect() for rect in loaded_songs]
                            for rect in range(len(options_pos)):
                                rect_y_pos = options_pos[rect][1] + scroll_y + (10 * height) / 100 + ((19 * rect ) * height) / 100 #changes the y value of the rect according to the scroll
                                if (rect_y_pos < mouse[1] < rect_y_pos + (14 * height) / 100):
                                    return loaded_songs[rect].song_file, True,loaded_songs[rect].song_name

                    elif event.button == 4:
                        scroll_y = min(scroll_y + 15, 0)
                        
                    elif event.button == 5: 
                        scroll_y = max(scroll_y - 15, -1 * len(loaded_songs) * (14 * height) / 100 - (10 * height) / 100) #max changes the max scroll value
            
            screen.blit(background,(0,0))
            screen.blit(scores_surface, ((3 * width) / 100 , (3 * height) / 100)) 
            
            for item in range(len(loaded_songs)):
                y_modifier = ((10 * height) / 100 ) + ((item * 19) * height) / 100 
                screen.blit(loaded_songs[item].option, (((width / 2) + (loaded_songs[item].song_rect_x / 2) - ((10 * width) / 100), scroll_y + y_modifier))) #Blit the updated surface onto the screen
                angle += 2
                rotated_button = pg.transform.rotate(button, angle)
                rect = rotated_button.get_rect(center = ((12 * width) / 100 - (4 * height) / 100 ,height - (12 * width) / 100 + (7 * height) / 100))
                screen.blit(rotated_button, (rect.x, rect.y))
                screen.blit(font,((12 * width) / 100 - (4 * height) / 100  - font.get_rect().width / 2,height - (12 * width) / 100 + (7 * height) / 100 - font.get_rect().height / 2))
            
            pg.display.flip()
            clock.tick(60)
        

#Make the scores a black outline with white text
#Make A text that says scores
#Add the song name to the score board