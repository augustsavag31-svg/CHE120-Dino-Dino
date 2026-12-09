# !/usr/bin/python
# -*- coding: utf-8 -*-

#imports the required libraries for the game to run (as)

#datetime provides date and time functionality, primarily for how this game switches
#the backround colour between a daytime and nightime appearance, based on the current time (as)
import datetime
#this makes it easier to locate files which are stored in the assets folder regardless
#of the opperating system in use (as)
import os
#importing random allows elements of the game to be randomized, this is primarily used
#for ensuring the map is unpredictible, with a different obstacle arrangement each time (as)
import random
#imports the treading module, threading allows multiple tasks to run independently, on seperate threads
#chromedino uses a thread to launch the game menu indepentetly of the main programs flow (as)
#import threading

#import the pygame library which provides the required functionality for graphics, sound
#input, and game development (as)
import pygame

#initializes pygame before using them to prepare the systems required for the game to run (as)
pygame.init()

# Global Constants

#CHANGES (as)
#initialize level, hat, and coin variables (as)

#LEVEL
level = 1

# CHANGE
# Level 1 keeps the smaller collision boxes.
# Level 2 uses the full original sprite-sized collision boxes. (SR)
def collision_box(rect, shrink_x, shrink_y):
    if level == 1:
        return rect.inflate(shrink_x, shrink_y)
    return rect.copy()

#COINS
coins = 0

#this defines the game windows size in pixels, defining this as a constant makes it easy
#to resize the game, if necessary (as)
#sets the height of the game window in pixels (as)
SCREEN_HEIGHT = 600
#sets the width of the game window in pixels (as)
SCREEN_WIDTH = 1100
#creates the main game window using the provided dimensions, allows graphics to be
#placed (drawn) onto the screen at coordinates relative to the windows pixels (as)
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

#sets the title displayed in the windows title bar ro read "Chrome Dino Runner" (as)
pygame.display.set_caption("Chrome Dino Runner")

#loads and applies a custom window icon, rather than the default pygame icon (as)
Ico = pygame.image.load("assets/DinoWallpaper.png")
pygame.display.set_icon(Ico)

#loads the two running images which will alternate to create a running animation
#these are stored in a list so the code can easily change the animation by indexing (as)

#hat images
party_picture = pygame.transform.scale_by(pygame.image.load(os.path.join("assets/Hats", "Party.png")).convert_alpha(), 1/15)
santa_picture = pygame.transform.scale_by(pygame.image.load(os.path.join("assets/Hats", "Santa.png")).convert_alpha(), 1/12)
fed_picture = pygame.transform.scale_by(pygame.image.load(os.path.join("assets/Hats", "Fed.png")).convert_alpha(), 1/13)
cone_picture = pygame.transform.scale_by(pygame.image.load(os.path.join("assets/Hats", "Cone.png")).convert_alpha(), 1/12)

#define hats for use in the store
hat = "none"

hats = [
    {"name": "Fedora", "id": "fed", "price": 15, "image": fed_picture},
    {"name": "Santa", "id": "santa", "price": 25, "image": santa_picture},
    {"name": "Party",  "id": "party", "price": 35, "image": party_picture},
    {"name": "Cone", "id": "cone", "price": 50, "image": cone_picture},
    ]

selected_hat = 0

owned_hats = set()

#CHANGE 
#conditionally loads images for goose level, if not in level one, will show dino sprites (as)
def load_hat_sprites():
    
    global RUNNING
    global JUMPING
    global DUCKING
    global hat
    global BIRD
    global BG
    global CLOUD
    global SMALL_CACTUS
    global LARGE_CACTUS
    if level == 1:
        SMALL_CACTUS = [
        pygame.transform.scale(pygame.image.load(os.path.join("assets/Nature", "Tree1.png")),(55, 80)),
        pygame.transform.scale(pygame.image.load(os.path.join("assets/Nature", "Tree2.png")),(56, 80)),
        pygame.transform.scale(pygame.image.load(os.path.join("assets/Nature", "Tree3.png")),(56, 87))
        ]
        
        LARGE_CACTUS = [
        pygame.transform.scale(pygame.image.load(os.path.join("assets/Nature", "Tree1.png")),(75, 110)),
        pygame.transform.scale(pygame.image.load(os.path.join("assets/Nature", "Tree2.png")),(80, 110)),
        pygame.transform.scale(pygame.image.load(os.path.join("assets/Nature", "Tree3.png")),(80, 120))
        ]
        BIRD = [
        pygame.transform.scale(pygame.image.load(os.path.join("assets/Nature", "Cloud.png")),(100, 70)),
        pygame.transform.scale(pygame.image.load(os.path.join("assets/Nature", "Cloud.png")),(100, 70))]
        
        CLOUD = pygame.transform.scale(pygame.image.load(os.path.join("assets/Nature", "Cloud_hats.png")),(80, 56))
        
        BG = pygame.image.load(os.path.join("assets/Nature", "Ground.png"))
        
        if hat == "fed":
            RUNNING = [
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_fed1.png")).convert_alpha(), (87, 99)),
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_fed2.png")).convert_alpha(), (87, 99))]
            JUMPING = pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_jump_fed.png")).convert_alpha(), (87, 99))
            DUCKING = [
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_duck_fed1.png")).convert_alpha(), (118, 60)),
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_duck_fed2.png")).convert_alpha(), (118, 60))]
            
        elif hat == "party":
            RUNNING = [
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_party1.png")).convert_alpha(), (87, 110)),
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_party2.png")).convert_alpha(), (87, 110))]
            JUMPING = pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_jump_party.png")).convert_alpha(), (87, 110))
            DUCKING = [
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_duck_party1.png")).convert_alpha(), (118, 60)),
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_duck_party2.png")).convert_alpha(), (118, 60))]
        elif hat == "santa":
            RUNNING = [
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_santa1.png")).convert_alpha(), (87, 97)),
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_santa2.png")).convert_alpha(), (87, 97))]
            JUMPING = pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_jump_santa.png")).convert_alpha(), (87, 97))
            DUCKING = [
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_duck_santa1.png")).convert_alpha(), (118, 60)),
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_duck_santa2.png")).convert_alpha(), (118, 60))]
        elif hat == "cone":
            RUNNING = [
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_cone1.png")).convert_alpha(), (87, 96)),
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_cone2.png")).convert_alpha(), (87, 96))]
            JUMPING = pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_jump_cone.png")).convert_alpha(), (87, 96))
            DUCKING = [
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_duck_cone1.png")).convert_alpha(), (118, 60)),
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_duck_cone2.png")).convert_alpha(), (118, 60))]
        else:
            RUNNING = [
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_sprite1.png")).convert_alpha(), (87, 94)),
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_sprite2.png")).convert_alpha(), (87, 94))]
            JUMPING = pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_sprite_jump.png")).convert_alpha(), (87, 94))
            DUCKING = [
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_sprite_duck1.png")).convert_alpha(), (118, 60)),
            pygame.transform.scale(pygame.image.load(os.path.join("assets/Geese", "goose_sprite_duck2.png")).convert_alpha(), (118, 60))]
    else:
        RUNNING = [
        pygame.image.load(os.path.join("assets/Dino", "DinoRun1.png")),
        pygame.image.load(os.path.join("assets/Dino", "DinoRun2.png")), ]
        
        JUMPING = pygame.image.load(os.path.join("assets/Dino", "DinoJump.png"))
        
        DUCKING = [
        pygame.image.load(os.path.join("assets/Dino", "DinoDuck1.png")),
        pygame.image.load(os.path.join("assets/Dino", "DinoDuck2.png")),]
        
        SMALL_CACTUS = [
        pygame.image.load(os.path.join("assets/Cactus", "SmallCactus1.png")),
        pygame.image.load(os.path.join("assets/Cactus", "SmallCactus2.png")),
        pygame.image.load(os.path.join("assets/Cactus", "SmallCactus3.png")),]
        
        LARGE_CACTUS = [
        pygame.image.load(os.path.join("assets/Cactus", "LargeCactus1.png")),
        pygame.image.load(os.path.join("assets/Cactus", "LargeCactus2.png")),
        pygame.image.load(os.path.join("assets/Cactus", "LargeCactus3.png")),]
        
        BIRD = [
        pygame.image.load(os.path.join("assets/Bird", "Bird1.png")),
        pygame.image.load(os.path.join("assets/Bird", "Bird2.png")),
        ]
        
        CLOUD = pygame.image.load(os.path.join("assets/Other", "Cloud.png"))
        
        BG = pygame.image.load(os.path.join("assets/Other", "Track.png"))
        
#CHANGE: COIN
COIN = [pygame.transform.scale(pygame.image.load(os.path.join("assets/Coins", "Coin_Sprite_1.png")),(68, 68)),
        pygame.transform.scale(pygame.image.load(os.path.join("assets/Coins", "Coin_Sprite_2.png")),(47, 68)),
        pygame.transform.scale(pygame.image.load(os.path.join("assets/Coins", "Coin_Sprite_3.png")),(34, 68))
        ]


#defines the default font colouring used for rendering text, a tuple is used to represent
#RGB (red, green, blue), the current value will display as black (as)
FONT_COLOR=(0,0,0)

#AS
#this class contains the dinosaur, controlling running, jumping, and animation (as)
class Dinosaur:
    
    #defines the default horizontal position of the dinosaur, it remains at a fixed
    #x position while the obstacles move towards it (as)
    X_POS = 80
    #defines the default verticle position of the dinosaur, this is applicable
    #when the dinosaur is running on the ground (as)
    Y_POS = 310
    #defines the verticle position for when the dinosaur is ducking (as)
    Y_POS_DUCK = 340
    #defines the inital upwards velocity when the dinosaur jumps, which determines how high it jumps (as)
    JUMP_VEL = 8.5
    
    #uses the initializer __init__ to assign the dinosaur multiple attributes upon creation
    #this is done so any dinosaur created in the game has the necessary information (as)
    def __init__(self):
        #this stores the associated images sets for ducking, running, and jumping (as)
        self.duck_img = DUCKING
        self.run_img = RUNNING
        self.jump_img = JUMPING
        
        #assigning each of the dinosaurs potential states true or false
        #none of these should be true at the same time as the dinosaur cannot, for example
        #duck and jump at the same time (as)
        self.dino_duck = False 
        #only state set to true as the dinosaur default is to be on the ground (running) (as)
        self.dino_run = True 
        self.dino_jump = False
        
        #the step index is used to track the animation progress, allowing the code to switch 
        #between DinoRun1 and DinoRun2 so the dinosaur appears to be running (as)
        self.step_index = 0
        #current jump velocity strats at the default value, during a jump this value changes
        #each frame in order to mimic gravity and create a smooth jumping motion (as)
        self.jump_vel = self.JUMP_VEL
        #the game will start with the first frame of the dinosaurs running animation (as)
        self.image = self.run_img[0]
        #creates a rectangle around the dinosaurs sprite, this will be used for positioning
        #the dinosaur, as well as collision detection (as)
        
        #CHANGE
        self.dino_rect_ = self.image.get_rect() #temporary place holder/rectangle around the sprite (as)
        #self.dino_rect = self.dino_rect_.inflate(-60,-30) #decrease the size of the dinosaurs rectangle to
        #improve the visuals of collisions (as)
        self.dino_rect = collision_box(self.dino_rect_, -60, -30)
        self.dino_rect.center = self.dino_rect_.center
        #CHANGE: now collisions depend on collision box  and aligns with sprite
        
        #set the position equal to the dinosaur's initial position on the screen (as)
        self.dino_rect.x = self.X_POS
        self.dino_rect.y = self.Y_POS
    
    #update will update the data associated with the dinosaur every frame, it determines
    #which movement behaviour should occur, updates the animation frmaes, as well as
    #processing/executing user input through the keyboard (as)
    def update(self, userInput):
        #the following three if statements are evaluated based on the dinosaurs current
        #movement state, it executes the movement function which is correlated to said state (as)
        #once again, only one of these may be true at once (as)
        if self.dino_duck:
            self.duck()
        if self.dino_run:
            self.run()
        if self.dino_jump:
            self.jump()
        #resets the animation cycle after both frames have been displayed, allowing for a 
        #simple, continuous, and looping animation while the dinosaur is running or jumping (as)
        if self.step_index >= 10:
            self.step_index = 0
            
        #CHANGE - used to test new rectangles (as)  
        #pygame.draw.rect(SCREEN, (255, 0, 0), self.dino_rect, 2)
        
        
        #this statement will put the dinosaur into the jump state if the user presses either
        #the up arrow key or the space bar, assuming the dinosaur is not already in a jump,
        #this caveat is what prevents double jumping (as)
        if (userInput[pygame.K_UP] or userInput[pygame.K_SPACE]) and not self.dino_jump:
            self.dino_duck = False #duck and run are false as only one may be true, which is now jump (as)
            self.dino_run = False
            self.dino_jump = True
        #this statement will put the dinosaur into the duck state is the user presses the 
        #down arrow key, once again with the caveat that the dinosaur is not jumping
        #this is inorder to prevent using the down state to cut a jump short (as)
        elif userInput[pygame.K_DOWN] and not self.dino_jump:
            self.dino_duck = True
            self.dino_run = False #once again, only duck can be true (as)
            self.dino_jump = False
        #if neither of the above statements are occuring, not in a jump or pressing the down arrow,
        #then the dinosaur must be in the run state (as)
        elif not (self.dino_jump or userInput[pygame.K_DOWN]):
            self.dino_duck = False #only run can be true (as)
            self.dino_run = True
            self.dino_jump = False

    #handles animation and positioning for when the dinosaur is in the duck state (as)
    def duck(self):
        #assigns the image to alternate betweeen the two ducking animation frames based on the current step
        #the use of integer division ensures the animation appears smoother as each sprite
        #is visible for more ticks
        #this works becuase the step index resets at 10, and therefore the integer division will
        #always result in 0 or 1, which are the indexes of the sprites DinoDuck1 and DinoDuck2
        #in duck_img (as)
        self.image = self.duck_img[self.step_index // 5]
        
        #OLD CODE/COMMENTS
        #sets the dinosaurs rectangle to match the dimentions of the current duck image (as)
        #self.dino_rect = self.image.get_rect()
        #the dinosaur remains at its default horizontal position (as)
        #self.dino_rect.x = self.X_POS
        #lowers the sprite to the previously defined verticle position for during the duck state (as)
        #self.dino_rect.y = self.Y_POS_DUCK
        
        #CHANGE (as)
        self.dino_rect_ = self.image.get_rect() #temp rectangle (as)
        self.dino_rect_.x = self.X_POS #define x and y positions (as)
        self.dino_rect_.y = self.Y_POS_DUCK

        #self.dino_rect = self.dino_rect_.inflate(-60, -50) #deflate rectangle for better appearance of collisions (as)
        self.dino_rect = collision_box(self.dino_rect_, -60, -30)
        #CHANGE - depends on collision box for level 
        self.dino_rect.center = self.dino_rect_.center #center new rectangle (as)

        #self.dino_rect = temp_rect.inflate(-60, -50)
        
        #increases the step_index to allow the animation cycle to occur as previously described (as)
        self.step_index += 1
    
    #handles the animation and positioning for when the dinosuar is in the run state (as)
    def run(self):
        #assigns the image to alternate betweeen the two running animation frames based on the current step
        #the use of integer division ensures the animation appears smoother as each sprite
        #is visible for more ticks
        #this works becuase the step index resets at 10, and therefore the integer division will
        #always result in 0 or 1, which are the indexes of the sprites DinoRun1 and DinoRun2
        #in run_img (as)
        self.image = self.run_img[self.step_index // 5]
        
        #OLD CODE
        #sets the dinosaurs rectangle to match the dimentions of the current run image (as)
        #self.dino_rect = self.image.get_rect()
        
        #CHANGE
        self.dino_rect_ = self.image.get_rect() #temporary rectangle (as)
        self.dino_rect_.x = self.X_POS #set position (as)
        self.dino_rect_.y = self.Y_POS

        #self.dino_rect = self.dino_rect_.inflate(-60, -30) #deflate and center smaller rectangle for collisions(as)
        self.dino_rect = collision_box(self.dino_rect_, -60, -30)
        #CHANGE - Adjusts for new level function, now depends on collision_box
        self.dino_rect.center = self.dino_rect_.center
        
        #OLD CODE
        #the dinosaur remains at its default horizontal position (as)
        #self.dino_rect.x = self.X_POS
        #the dinosaur is set to its default vertical position, which is on the ground (as)
        #self.dino_rect.y = self.Y_POS
        
        
        #increases the step_index to allow the animation cycle to occur as previously described (as)
        self.step_index += 1

    #handles the animation and positioning for when the dinosaur is in the jump state
    #this includes adjusting the dinosaur's vertical velocity to decrease as the jump occurs,
    #creating a smooth arc (as)
    def jump(self):
        #sets the dinosaur to appear as the jumping sprite
        self.image = self.jump_img
        if self.dino_jump:
            
            #OLD CODE\COMMENTS
            #adjust the dinosaur's verticle position based on it's current velocity 
            #positive velocity resulting in upwards displacement, negative velocity resulting
            #in downwards displacement (as)
            #self.dino_rect.y -= self.jump_vel * 4
            
            #CHANGES (as)
            self.dino_rect_.y -= self.jump_vel * 4 #Use rect_ to define velocity (as)
            self.dino_rect.center = self.dino_rect_.center #center collision rect based on rect_ (as)

            #reduce the velocity slightly each jump to simulate gravity (as)
            self.jump_vel -= 0.8
        #if the current jump velocity is less than the negative of the initial jump velocity,
        #the dinosaur must be back on the ground, and therefore the jump values must be reset
        #this will allowing the dinosaur to return the the run state because of update (as)
        if self.jump_vel < -self.JUMP_VEL:
            self.dino_jump = False
            self.jump_vel = self.JUMP_VEL

    #this is how the dinosaur's sprite is placed into the visual representation presented
    #to the user, it takes a copy of the current image and places it on the game screen
    #according to the dinosaurs current position (as)
    def draw(self, SCREEN):
#<<<<<<< Updated upstream
        #SCREEN.blit(self.image, (self.dino_rect.x, self.dino_rect.y))

#SR
#=======
        #SCREEN.blit(self.image, (self.dino_rect.x, self.dino_rect.y))
        SCREEN.blit(self.image, self.dino_rect_)
        
        #used to test rects
        #pygame.draw.rect(SCREEN, (0, 255, 0), self.dino_rect_, 2)  # sprite rect
        #pygame.draw.rect(SCREEN, (255, 0, 0), self.dino_rect, 2)   # collision rect
#sana
#>>>>>>> Stashed changes
class Cloud:
    #this class creates the decorative clouds in the background, 
    #it has no collision
    #has no effect on gameplay (SR)
    def __init__(self):
        self.x = SCREEN_WIDTH + random.randint(800, 1000)
        #starts the cloud off the right edge of the screen by a random distance, so clouds
        #do not all appear at the same time (SR)
        self.y = random.randint(50, 100)
        #picks a random height near the top of the screen for the cloud (SR)
        self.image = CLOUD
        #uses the cloud image loaded at the top of the file (SR)
        self.width = self.image.get_width()
        #stores the image width so the code can tell when the cloud has fully left the screen (SR)

    def update(self):
        self.x -= game_speed
        #moves the cloud left by the current game speed, so clouds speed up as the game does (SR)
        if self.x < -self.width:
            #checks if the cloud has completely moved off the left side of the screen (SR)
            self.x = SCREEN_WIDTH + random.randint(2500, 3000)
            self.y = random.randint(50, 100)
            #instead of deleting the cloud, it is moved back past the right edge with a new
            #random height, and the larger range means it takes longer to reappear (SR)

    def draw(self, SCREEN):
        SCREEN.blit(self.image, (self.x, self.y))
        #draws the cloud image onto the screen at its current position (SR)

#AJ
#This class contains code for obstacles such as cacti and birds
class Obstacle:
    def __init__(self, image, type): 
        #store the obstacle images and selects which image to choose (AJ)
        self.image = image 
        self.type = type 
        #creates a rectangle around the obstacle which is used for posistioning (AJ)
        #Also detects collisions with the dinosaur (AJ)
        #self.rect = self.image[self.type].get_rect() 
        
        #CHANGE: decrease the size of obstacles rectangles to improve visuals (as)
        self.rect_ = self.image[self.type].get_rect()
        self.rect_.x = SCREEN_WIDTH

        #self.rect = self.rect_.inflate(-50, -20)
        self.rect = collision_box(self.rect_, -50, -20)
        #Change - dependent on collision box for level definition
        self.rect.center = self.rect_.center
        
        
        #starts the obstacle at the right side of the screen
        #self.rect.x = SCREEN_WIDTH 
        
#updates the postion of the obstacle as the game runs (AJ)
    def update(self):
        #moves obstacle to the left based on the current game speed (AJ)
        #self.rect.x -= game_speed 
        #checks if the obstacle has completely moved off the screen (AJ)
        #if self.rect.x < -self.rect.width:
            #removes obstacles once they leave the screen(AJ)
            #obstacles.pop() 
        self.rect_.x -= game_speed

        #self.rect = self.rect_.inflate(-50, -20) #CHANGE: create and center smaller rect for collisions (as)
        self.rect = collision_box(self.rect_, -50, -20)
        #Change - dependent on collision box for level definition
        self.rect.center = self.rect_.center

        if self.rect_.x < -self.rect_.width:
            obstacles.pop()
#displays the obstacle at its current postion on the screen (AJ)
    def draw(self, SCREEN):
        #SCREEN.blit(self.image[self.type], self.rect) 

        SCREEN.blit(self.image[self.type], self.rect_)
        
        #Used to test rect (as)
        #pygame.draw.rect(SCREEN, (255, 0, 0), self.rect, 2)
        
#this class creates small catus obstacles using the Obstacle class (AJ)
class SmallCactus(Obstacle):
    def __init__(self, image):
        self.type = random.randint(0, 2) 
        #randomly selects one of the three small cactus images (AJ)
        super().__init__(image, self.type)
        
        #sets vertical postion of the small cactus (AJ)
        #self.rect.y = 325
        
        #CHANGES (as)
        self.rect_.y = 340

        #self.rect = self.rect_.inflate(-50, -20) #create smaller rect for collisions (as)
        self.rect = collision_box(self.rect_, -50, -20)
        #Change - dependent on collision box for level definition
        self.rect.center = self.rect_.center #center rect (as)
        
        #Used to test rects
        #pygame.draw.rect(SCREEN, (255, 0, 0), self.rect, 2)
        
#this class creates large cactus obstacles using the Obstacle class (AJ)
class LargeCactus(Obstacle):
    def __init__(self, image):
        self.type = random.randint(0, 2) 
        #randomly selects one of the three large cactus images (AJ)
        super().__init__(image, self.type)
        #sets vertical postion of the small cactus (AJ)
        #self.rect.y = 300
        
        #CHANGES
        self.rect_.y = 315
        
        #self.rect = self.rect_.inflate(-50, -20) #create smaller rect for collisions (as)
        self.rect = collision_box(self.rect_, -50, -20)
        #Change - dependent on collision box for level definition
        self.rect.center = self.rect_.center #center rect (as)
        
        #Used to test rects
        #pygame.draw.rect(SCREEN, (255, 0, 0), self.rect, 2) 
        
        
#this class creates bird obstacles and controls their animation (AJ)
class Bird(Obstacle):
    BIRD_HEIGHTS = [270, 290, 320] #CHANGE: decrease lowest height from 250 to 270
    #to account for rectangle size changes
    #defines three possible heights where birds can appear (AJ)

    def __init__(self, image):
        self.type = 0
        #selects first bird image and uses the Obstacle class to set up the bird (AJ)
        super().__init__(image, self.type)
        self.rect_.y = random.choice(self.BIRD_HEIGHTS) 
        #randomly choosesone of three heights for the bird (AJ)
        
        #CHANGES (as)
        #self.rect = self.rect_.inflate(-50, -20) #deflates the rect so collision are better (as)
        self.rect = collision_box(self.rect_, -50, -20)
        #Change - dependent on collision box for level definition
        self.rect.center = self.rect_.center #center rect (as)
        
        self.index = 0 
        #starts animation counter at 0

#displays the bird and creates the flying animation (AJ)
    def draw(self, SCREEN):
        if self.index >= 9:
            self.index = 0
        #resets the counter so the animstion can repeat
        SCREEN.blit(self.image[self.index // 5], self.rect_)
        #switches between bird images to create flying animation effect
        self.index += 1
        #increases the counter to continue the animation
        
        #used to test rects(as)
        #pygame.draw.rect(SCREEN, (255, 0, 0), self.rect, 2)
        
class Coin(Obstacle):
    COIN_HEIGHTS = [270, 290, 320] #CHANGE: decrease lowest height from 250 to 270
    #to account for rectangle size changes
    #defines three possible heights where birds can appear (AJ)

    def __init__(self, image):
        #print("Coin Created")
        self.type = 0
        #selects first bird image and uses the Obstacle class to set up the bird (AJ)
        super().__init__(image, self.type)
        self.rect_.y = random.choice(self.COIN_HEIGHTS) 
        #randomly choosesone of three heights for the bird (AJ)
        
        #CHANGES (as)
        self.rect = self.rect_.inflate(-50, -20) #deflates the rect so collision are better (as)
        self.rect.center = self.rect_.center #center rect (as)
        
        self.index = 0 
        #starts animation counter at 0

#displays the bird and creates the flying animation (AJ)
    def draw(self, SCREEN):
        if self.index >= 18:
            self.index = 0
        #resets the counter so the animstion can repeat
        SCREEN.blit(self.image[self.index // 6], self.rect) 
        #switches between bird images to create flying animation effect
        self.index += 1
        #increases the counter to continue the animation
        #print("Coin Drawn")
        #used to test rects(as)
        #pygame.draw.rect(SCREEN, (255, 0, 0), self.rect, 2)
        
#es
#note that global allows a global variable to be accessed
#from inside a function instead of the function making a
#new local variable
#the global variable can also be modified

def main(selected_level):
    
    global game_speed, x_pos_bg, y_pos_bg, points, obstacles, coins, level

    #CHANGE: Set the selected level before loading the sprites.
    level = selected_level
    
    load_hat_sprites()
    
    #so this uses global variables(es)
    run = True
    died = False
    #dino runs continuously (es)
    clock = pygame.time.Clock()
    #using builtin functions to get a clock (es) ??
    player = Dinosaur()
    cloud = Cloud()
    game_speed = 20
    x_pos_bg = 0
    y_pos_bg = 380
    #x and y positions of background (es)
    points = 0
    font = pygame.font.Font("freesansbold.ttf", 20)
    obstacles = []
    
    #removed add coin
    
#hello
#_________ deathcount=0 removed since deathcount menu removed (SR)
    pause = False
#main initializes variables and settings for game (es)
    def score():
        global points, game_speed
        #again using variables from outside function (es)
        points += 1
        if points % 100 == 0:  #when score reaches multiples of 100 (es)
            game_speed += 1    #increase the game speed (es)
        current_time = datetime.datetime.now().hour
        with open("score.txt", "r") as f:
            score_ints = [int(x) for x in f.read().split()]  
            highscore = max(score_ints)
            if points > highscore:
                highscore=points    #sets highscore & overwrites as necessary (es)
            text = font.render("High Score: "+ str(highscore) + "  Points: " + str(points), True, FONT_COLOR)
        textRect = text.get_rect()  #makes text rectangle? (es)
        textRect.center = (900, 40)  #centres text rectangle at (900, 40) (es)
        SCREEN.blit(text, textRect)
        
        #displaying coin score (just took code from above)
        # CHANGE: Only display the coin counter in Level 1. (SR)
        if level == 1:
            coin_text = font.render("Coins: " + str(coins), True, FONT_COLOR)
            coin_rect = coin_text.get_rect()
            coin_rect.center = (1000, 60)
            SCREEN.blit(coin_text, coin_rect)

    def background():
        global x_pos_bg, y_pos_bg
        #using the global variables for 
        #background position coordinates
        #es
        image_width = BG.get_width()
        SCREEN.blit(BG, (x_pos_bg, y_pos_bg))
        SCREEN.blit(BG, (image_width + x_pos_bg, y_pos_bg))
        #sets up background graphics (es)
        if x_pos_bg <= -image_width:
            SCREEN.blit(BG, (image_width + x_pos_bg, y_pos_bg))
            x_pos_bg = 0
        x_pos_bg -= game_speed
#i don't really know what this does but i think maybe it
#scrolls the background graphics by so it looks like 
#the dino is running. can someone confirm? (es)
    def unpause():
        nonlocal pause, run
        pause = False
        run = True
#function to unpause the game (es)
    def paused():
        nonlocal pause
        pause = True
        font = pygame.font.Font("freesansbold.ttf", 30)
        #font settings (es)
        text = font.render("Game Paused, Press 'u' to Unpause", True, FONT_COLOR)
        #displays paused message (es)
        textRect = text.get_rect()
        textRect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT  // 3)
        SCREEN.blit(text, textRect)
        pygame.display.update()
#function to pause the game (es)
        while pause:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_u:
                    unpause()
#allows game to quit or unpaused (es)
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                run = False
                paused()

        current_time = datetime.datetime.now().hour
        if 7 < current_time < 19:
            if level == 1: #so new level is blue and original is white (as)
                SCREEN.fill((173, 216, 250))
            else:
                SCREEN.fill((255, 255, 255))
        else:
            if level == 1: #so new level is blue and original is black (as)
                SCREEN.fill((16, 24, 60))
            else:
                SCREEN.fill((0, 0, 0))
            
        userInput = pygame.key.get_pressed()

        player.draw(SCREEN)
        player.update(userInput)

        # CHANGE: Generate obstacles according to the selected level.
        if len(obstacles) == 0:
        
            # Level 1 keeps the original Goose obstacle-generation system.
            if level == 1:
                if random.randint(0, 2) == 0:
                    obstacles.append(SmallCactus(SMALL_CACTUS))
                elif random.randint(0, 2) == 1:
                    obstacles.append(LargeCactus(LARGE_CACTUS))
                elif random.randint(0, 2) == 2:
                    obstacles.append(Bird(BIRD))
                else:
                    obstacles.append(Coin(COIN))
        
            # Level 2 only generates the original Dino obstacles.
            else:
                obstacle_type = random.randint(0, 2)
        
                if obstacle_type == 0:
                    obstacles.append(SmallCactus(SMALL_CACTUS))
                elif obstacle_type == 1:
                    obstacles.append(LargeCactus(LARGE_CACTUS))
                else:
                    obstacles.append(Bird(BIRD))
                
        
        #adds random obstacles when there are none i think (es)

        #for obstacle in obstacles:
            #obstacle.draw(SCREEN)
           # obstacle.update()
           # if player.dino_rect.colliderect(obstacle.rect):
             #   pygame.time.delay(2000)
             #   death_count += 1
             #   menu(death_count)
                
        for obstacle in obstacles:
            obstacle.draw(SCREEN)
            obstacle.update()
            
            #Coin collection logic adapted from Mario.py, lines 196-211
             #from the original Super Mario game (AJ)   
            if player.dino_rect.colliderect(obstacle.rect):

                #checks if the object is a coin (AJ)
                # CHANGE: Only collect coins in Level 1. (SR)
                if level == 1 and isinstance(obstacle, Coin):
                    coins += 1
                    obstacles.remove(obstacle)
                    print("Coins:", coins)
                    break
                #ends the game if the object is an obstacle (AJ)
                else:
                    pygame.time.delay(500)
                    died = True
                    run = False
                    break

        if died:
            break

        background()

        cloud.draw(SCREEN)
        cloud.update()

        score()

        pygame.display.update()
        clock.tick(30)

    return died

# SR ------------------------ COMMENTED OUT TO MAKE NEW MENU (SR)

#death_count is passed in from main, 
#0 means the game has just been opened, anything
#>0 means the player has died at least once 
#and the restart screen should show (sr)

#def menu(death_count): 
    #global points
    #allows function to access 'points' variable from outside the function
    #points is only created in main, so it is only safe to 
    #read here after a death (SR)
    #global FONT_COLOR
    #font colour is changed depending on whether it is day or night
    #global is needed so the new colour is stored in the module level FONT_COLOR (SR)
    #run = True
    #controls the menu loop, it keeps redrawing the screen 
    #until the player presses a key (SR)
    #while run:
       # current_time = datetime.datetime.now().hour
        #Gets the current hour to check if it is daytime or nighttime 
        #To depict color of game
     
        #if 7 < current_time < 19:
            #checks if the current time is between 7am and 7pm
      #      FONT_COLOR=(0,0,0)
            #sets the text colour to black for daytime
      #      SCREEN.fill((255, 255, 255))
            #sets the background to white (SR)
            
      #  else:
            #FONT_COLOR=(255,255,255)
            #sets the text colour to white for nighttime
        #    SCREEN.fill((128, 128, 128)) #sets the background to grey
      #  font = pygame.font.Font("freesansbold.ttf", 30)
        #sets the font and size used for menu text

     #   if death_count == 0:
            #checks if the game is being opened for the first time
    #        text = font.render("Press any Key to Start", True, FONT_COLOR)
            #only the start message is needed as there is no score to show yet (SR)
     #   elif death_count > 0:
            #if the player has already died, the restart menu
            #is displayed instead
      #      score = font.render("Your Score: " + str(points), True, FONT_COLOR)
       #     scoreRect = score.get_rect()
        #    scoreRect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50)
         #   SCREEN.blit(score, scoreRect)
            #renders the score from the run that just ended and centres it
            #50 pixels below the middle of the screen (SR)
          #  f = open("score.txt", "a")
          # f.write(str(points) + "\n")
          # f.close()
            #opens score.txt in append mode and saves this run's score on a new line,
            #append is used so previous scores are kept and not overwritten (SR)
        #    with open("score.txt", "r") as f:
                #opens the score file in append mode so new 
                #scores can be added without deleting old ones (SR)
        #        score = (
       #             f.read()
        #        )  #Read all file in case values are not on a single line
        #        score_ints = [int(x) for x in score.split()]  
                # Convert strings to ints
                #splits the text into separate numbers and converts each to an integer (SR)
        #    highscore = max(score_ints)
            #finds the largest saved score, note that the original comment said sum
            #but max is used, so this finds the high score and not a total (SR)
        #    hs_score_text = font.render(
        #        "High Score : " + str(highscore), True, FONT_COLOR
        #    )
        #    hs_score_rect = hs_score_text.get_rect()
        #    hs_score_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100)
        #    SCREEN.blit(hs_score_text, hs_score_rect)
            #renders and centres the high score 100 pixels below the middle of the screen (SR)
     #   textRect = text.get_rect()
     #   textRect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
     #   SCREEN.blit(text, textRect)
        #centres whichever message was chosen above (start or restart) in the middle
        #of the screen and draws it (SR)
   #     SCREEN.blit(RUNNING[0], (SCREEN_WIDTH // 2 - 20, SCREEN_HEIGHT // 2 - 140))
        #draws the first running sprite above the text as decoration (SR)
    #    pygame.display.update()
        #updates the display so everything drawn this loop becomes visible (SR)
     #   for event in pygame.event.get():
            #checks for events such as key presses or 
            #attempts to close the game (SR)
         #   if event.type == pygame.QUIT:
          #      run = False
          #      pygame.display.quit()
          #      pygame.quit()
          #      exit()
                #shuts down the display and pygame before closing the program (SR)
          #  if event.type == pygame.KEYDOWN:
          #      main()
                #any key press starts a new game by calling main (SR)




#t1 = threading.Thread(target=menu(death_count=0), daemon=True)
#creates a thread meant to run the menu separately from the main program, daemon=True
#closes it automatically when the program exits (SR)

#target=menu(death_count=0) calls menu immediately instead of passing it to the
#thread, so the game actually runs on the main thread, target=menu, 
#args=(0,) would fix this (SR)
#t1.start()
#would normally start the thread, 
#but is never reached while the game is running as the
#line above does not finish until the program closes (SR)



def start_menu():
    global FONT_COLOR 
    global points
    global coins
    global hats
    global hat
    global selected_hat
    global level
    selected_hat = None
    
    load_hat_sprites()
    
    current_menu = "main"
    running = True
    highscore = 0

    font = pygame.font.Font("freesansbold.ttf", 30)
    title_font = pygame.font.Font("freesansbold.ttf", 50)

    #resets the high score whenever the application is opened (AJ)
    with open("score.txt", "w") as f:
            f.write("0\n")

    # Save score and calculate high score
    def save_score():
        with open("score.txt", "a") as f:
            f.write(str(points) + "\n")

        with open("score.txt", "r") as f:
            scores = [int(x) for x in f.read().split()]

        return max(scores)

    while running:
        # givens menu colour and backrgound 
        current_time = datetime.datetime.now().hour

        if 7 < current_time < 19:
            FONT_COLOR = (0, 0, 0)
            SCREEN.fill((255, 255, 255))
        else:
            FONT_COLOR = (255, 255, 255)
            SCREEN.fill((128, 128, 128))

        # MAIN MENU - gives menu text to indicate next steps 
        if current_menu == "main":

            title = title_font.render("DINO DINO", True, FONT_COLOR)
            SCREEN.blit(title, title.get_rect(
                center=(SCREEN_WIDTH // 2, 150)
            ))

            options = [
                "Press 1 to Play",
                "Press 2 for Level Selection",
                "Press 3 for Shop",
                "Press Q to Quit"
            ]

            for i in range(len(options)):
                text = font.render(options[i], True, FONT_COLOR)
                SCREEN.blit(text, text.get_rect(
                    center=(SCREEN_WIDTH // 2, 270 + i * 55)
                ))

            SCREEN.blit(RUNNING[0], (SCREEN_WIDTH // 2 - 40, 490))

        # LEVEL SELECTION
        elif current_menu == "levels":

            title = title_font.render("SELECT LEVEL", True, FONT_COLOR)
            SCREEN.blit(title, title.get_rect(
                center=(SCREEN_WIDTH // 2, 150)
            ))

            options = [
                "Press 1 for Level 1",
                "Press 2 for Level 2",
                "Press ESC to Go Back"
            ]

            for i in range(len(options)):
                text = font.render(options[i], True, FONT_COLOR)
                SCREEN.blit(text, text.get_rect(
                    center=(SCREEN_WIDTH // 2, 280 + i * 60)
                ))

        # SHOP (as)
        elif current_menu == "shop":
            shop_text_color = (0, 0, 0)
            title = title_font.render("W-STORE", True, FONT_COLOR)
            SCREEN.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, 60)))
            
            #pygame.draw.rect(SCREEN,(255, 255, 255),(60, 100, 980, 300))
            
            #pygame.draw.rect(SCREEN,FONT_COLOR,(60, 100, 980, 300),2)
            
            positions = [
                (140,120), #Fedora
                (590,120), #Santa
                (140,290), #Party
                (590,290) #Cone
                ]
            
            for i, item in enumerate(hats):
                
                x,y = positions[i]
                pygame.draw.rect(SCREEN,(240, 240, 240),(x-15, y-15, 360, 125))
                pygame.draw.rect(SCREEN,shop_text_color,(x-15, y-15, 360, 125),2)
                #highlight selected hat
                
                if selected_hat == i:
                    pygame.draw.rect(SCREEN, (255, 255,0), (x-15,y-15,360,125), 3)
                
                #hat image
                SCREEN.blit(item["image"], (x,y))
                
                text_x = x + item["image"].get_width() + 20
                
                #hat name
                name_text = font.render(f"[{i+1}] {item['name']}", True, shop_text_color)
                SCREEN.blit(name_text,(text_x, y))
                
                #price
                price_text = font.render( f"Price: {item['price']}", True, shop_text_color)
                SCREEN.blit(price_text,(text_x, y+35))
                
                #action text only on selected hat
                if selected_hat == i:
                    if item["id"] not in owned_hats:
                        action = "P - Purchase"
                    elif item["id"] != hat:
                        action = "E - Equip"
                    else:
                        action = "E - Unequip"
                    action_text = font.render(action, True, shop_text_color)
                    SCREEN.blit(action_text,(text_x, y+70))
                    
            #Right side
            pygame.draw.rect(SCREEN, FONT_COLOR, (275,440,550,150), 2)
            current_title = font.render("CURRENT HAT", True, FONT_COLOR)
            SCREEN.blit(current_title, (470,480))
            current_hat = None
            
            for item in hats:
                if item["id"] == hat:
                    current_hat = item
                    break
            if current_hat is not None:
                SCREEN.blit(current_hat["image"], (300,465))
                current_name = font.render(current_hat["name"], True, FONT_COLOR)
                SCREEN.blit(current_name, (470,515))
                
            #Coins
            coins_text = font.render(f"Coins:{coins}", True, FONT_COLOR)
            SCREEN.blit(coins_text, (470,550))
            
            #Esc reminder
            help_text = font.render("ESC - Back", True, FONT_COLOR)

            SCREEN.blit(help_text, (850, 550))


        # GAME OVER
        elif current_menu == "death":

            title = title_font.render("GAME OVER", True, FONT_COLOR)
            SCREEN.blit(title, title.get_rect(
                center=(SCREEN_WIDTH // 2, 140)
            ))

            options = [
                "Your Score: " + str(points),
                "High Score: " + str(highscore),
                "Press R to Restart",
                "Press M for Main Menu"
            ]

            for i in range(len(options)):
                text = font.render(options[i], True, FONT_COLOR)
                SCREEN.blit(text, text.get_rect(
                    center=(SCREEN_WIDTH // 2, 250 + i * 55)
                ))

        pygame.display.update()

        # KEYBOARD INPUT
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.KEYDOWN:

                # MAIN MENU CONTROLS
                if current_menu == "main":

                    if event.key == pygame.K_1:
                        if main(level):
                            highscore = save_score()
                            current_menu = "death"

                    elif event.key == pygame.K_2:
                        current_menu = "levels"

                    elif event.key == pygame.K_3:
                        current_menu = "shop"

                    elif event.key == pygame.K_q:
                        pygame.quit()
                        exit()

                # LEVEL SELECTION CONTROLS
                elif current_menu == "levels":

                    if event.key == pygame.K_1:
                        if main(1):
                            highscore = save_score()
                            current_menu = "death"

                    elif event.key == pygame.K_2:
                        if main(2):
                            highscore = save_score()
                            current_menu = "death"

                    elif event.key == pygame.K_ESCAPE:
                        current_menu = "main"

                # SHOP CONTROLS
                elif current_menu == "shop":

                    if event.key == pygame.K_1:
                        selected_hat = 0

                    elif event.key == pygame.K_2:
                        selected_hat = 1

                    elif event.key == pygame.K_3:
                        selected_hat = 2

                    elif event.key == pygame.K_4:
                        selected_hat = 3

                    elif event.key == pygame.K_ESCAPE:
                        current_menu = "main"

                    elif event.key == pygame.K_p:
                        if selected_hat is not None:
                            selected = hats[selected_hat]

                            if selected["id"] not in owned_hats:
                                if coins >= selected["price"]:
                                    coins -= selected["price"]
                                    owned_hats.add(selected["id"])

                    elif event.key == pygame.K_e:
                        if selected_hat is not None:
                            selected = hats[selected_hat]
                            if hat == selected["id"]:
                                hat = "none"
                                
                            elif selected["id"] in owned_hats:
                                hat = selected["id"]
                        load_hat_sprites()

                # GAME OVER CONTROLS
                elif current_menu == "death":

                    if event.key == pygame.K_r:
                        if main(level):
                            highscore = save_score()
                            current_menu = "death"
                        else:
                            current_menu = "main"

                    elif event.key == pygame.K_m:
                        current_menu = "main"
#WILL COMMENT AFTER - first test code 

# Start the game
start_menu()