import pygame #menyiapkan modul pygame
from pygame.locals import * #menyiapkan modul pygame.locals
from sys import exit #menyiapkan modul exit
from pathlib import Path
from images import * #menyiapkan modul images

WIDTH, HEIGHT = 1440, 800
padding = 20
BASE_DIR = Path(__file__).resolve().parent.parent
player_walk_width = 120
player_walk_height = 160

screen = pygame.display.set_mode((WIDTH, HEIGHT)) #set ukuran window
pygame.init() #always need to initialize pygame 
window = pygame.display.set_mode((WIDTH, HEIGHT))#measuring window size 
pygame.display.set_caption("game in dreamcore") #set caption for the window
clock = pygame.time.Clock() #perform bikin stabil
font = pygame.font.Font(None, 30)  # Set the font and size for the text

def load_fullscreen(path):
    img = pygame.image.load(BASE_DIR / path).convert()
    scale = max(WIDTH / img.get_width(), HEIGHT / img.get_height())
    new_width = round(img.get_width() * scale)
    new_height = round(img.get_height() * scale)
    img = pygame.transform.scale(img, (new_width, new_height))
    x = (new_width - WIDTH) // 2
    y = (new_height - HEIGHT) // 2
    return img.subsurface((x, y, WIDTH, HEIGHT))

#background_image = pygame.transform.scale(pygame.image.load("gaming/images/park.jpeg"), (WIDTH, HEIGHT))  # Load the background image   
background = load_fullscreen("gaming/images/park.jpeg")  # Load the background image
forest_animal = load_fullscreen("gaming/images/forest_animal.png.jpeg")  # Load the forest background
street_afternoon = load_fullscreen("gaming/images/afternoon_street.png.jpeg")  # Load the street afternoon background
girl = load_fullscreen("gaming/images/girl.png.jpeg")  # Load the girl image
afternoon_street = load_fullscreen("gaming/images/streetafternoon.png.jpeg")  # Load the afternoon street background
street = load_fullscreen("gaming/images/street.png.jpeg")  # Load the street background
final_background = load_fullscreen("gaming/images/final_piece.png.jpeg")  # Load the final background

def load_character(path, height):
    img = pygame.image.load(BASE_DIR / path).convert_alpha()
    width = round(img.get_width() * height / img.get_height())
    return pygame.transform.scale(img, (width, height))

fairy = load_character("gaming/images/fairy_Godmother.png", 700)  # Load the fairy character image
girl_character = load_character("gaming/images/The_girl.png", 150)  # Load the girl character image



def draw_text_box(text):

    box_width = WIDTH - 70
    box_height = 120

    box_rect = pygame.Rect(
        40,
        HEIGHT - box_height - 40,
        box_width,
        box_height
    )

    # Draw dialogue box
    pygame.draw.rect(
        window,
        (0, 0, 0),
        box_rect,
        border_radius=20
    )

    # Wrap text into multiple lines
    words = text.split()
    lines = []
    current_line = ""

    max_width = box_width - padding * 2

    for word in words:
        test_line = current_line + word + " "

        if font.size(test_line)[0] <= max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line.strip())
            current_line = word + " "

    if current_line:
        lines.append(current_line.strip())

    # Display text
    y = box_rect.y + padding

    for line in lines:
        text_surface = font.render(
            line, True, (255, 255, 255)
        )

        window.blit(
            text_surface,
            (box_rect.x + padding, y)
        )

        y += font.get_height() + 5
    
def load_image(image_name, scale=None):
    img = pygame.image.load(BASE_DIR / image_name).convert_alpha()
    if scale:
        img = pygame.transform.scale(img, scale)
    return img

player_walk_images = [
    load_image(f"gaming/images/robot_walk_0{i}.png", (player_walk_width, player_walk_height))
    for i in range(1, 9)
]

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.sprites = player_walk_images
        self.current_sprite = 0
        self.image = self.sprites[0]
        self.rect = self.image.get_rect(midbottom=(200, HEIGHT - 40))

    def update(self, dx):
        if dx == 0:
            self.current_sprite = 0
        else:
            self.current_sprite = (self.current_sprite + 0.2) % len(self.sprites)
        self.image = self.sprites[int(self.current_sprite)]
        if dx < 0:
            self.image = pygame.transform.flip(self.image, True, False)
        self.rect.x += dx
        self.rect.clamp_ip(window.get_rect())

player = Player()  # Create an instance of the player sprite

def fade_to(scene):
    fade_surface = pygame.Surface((WIDTH, HEIGHT))
    fade_surface.fill((255, 255, 255))

    for a in range(0, 255, 5):
        fade_surface.set_alpha(a)
        window.blit(scene, (0, 0))
        window.blit(fade_surface, (0, 0))
        pygame.display.update()
        pygame.time.delay(10)

    screen.blit(scene, (0, 0))

    for a in range(255, 0, -5):
        fade_surface.set_alpha(a)
        window.blit(scene, (0, 0))
        window.blit(fade_surface, (0, 0))
        pygame.display.update()
        pygame.time.delay(10)

    pygame.event.clear(pygame.MOUSEBUTTONDOWN)

def draw_button():
    rect = pygame.Rect(WIDTH - 200, HEIGHT - 230, 150, 50)
    pygame.draw.rect(window, (0, 0, 0), rect, border_radius=10)
    text_surface = font.render("Next Scene", True, (255, 255, 255))
    window.blit(text_surface, text_surface.get_rect(center=rect.center))
    return rect

def draw():
    if state == "start":
        window.blit(background, (0, 0))  # Display the first scene
        window.blit(fairy, (370, 100))  # Display the fairy character image
        draw_text_box("knock knock!") #draw text on the window
        draw_button()
    elif state == "street":
        window.blit(street, (0, 0))  # Display the street background
        window.blit(player.image, player.rect)
        draw_button()
    elif state == "girl":
        window.blit(girl, (0, 0))  # Display the girl image
        window.blit(girl_character, (900, HEIGHT - 190))
        window.blit(player.image, player.rect)

state = "start"
key_pressed = False

running = True

while running:
    for event in pygame.event.get(): #processing event
        if event.type == pygame.QUIT: #player press x in window or device close the window
            running = False

        elif state == "start":
            if event.type == pygame.MOUSEBUTTONDOWN and draw_button().collidepoint(event.pos):
                fade_to(street)
                state = "street"

        elif state == "street":
            if event.type == pygame.MOUSEBUTTONDOWN and draw_button().collidepoint(event.pos):
                fade_to(girl)
                state = "girl"

        elif state == "girl":
            if event.type == pygame.KEYDOWN and not key_pressed:
                key_pressed = True

    if state != "start":
        keys = pygame.key.get_pressed() #get key pressed
        dx = 0
        if keys[pygame.K_LEFT]: #if key left pressed
            dx -= 5 #move player left
        if keys[pygame.K_RIGHT]: #if key right pressed
            dx += 5 #move player right
        player.update(dx)  # Update the player sprite animation

    draw()
    pygame.display.update() #update the display
    clock.tick(60)  # Limit the frame rate to 60 FPS

pygame.quit()
exit()
