import pygame

pygame.init()

screen_width, screen_height = 500, 500
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("My first game screen")

bg_color = (58, 58, 58)
rect_color = (255, 0, 0)
text_color = (255, 255, 255)

try:
    image = pygame.image.load('your_image.png')
    image = pygame.transform.scale(image, (300, 300))
except:
    image = pygame.Surface((300, 300))
    image.fill((200, 200, 200))

image_rect = image.get_rect(center=(screen_width // 2, screen_height // 2))

font = pygame.font.SysFont("Arial", 36)
text_surface = font.render("Hello Pygame!", True, text_color)
text_rect = text_surface.get_rect(center=(screen_width // 2, 50))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill(bg_color)
    
    pygame.draw.rect(screen, rect_color, (100, 420, 300, 50))
    screen.blit(image, image_rect)
    screen.blit(text_surface, text_rect)
    
    pygame.display.flip()

pygame.quit()
