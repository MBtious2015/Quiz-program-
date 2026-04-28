import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
FONT = pygame.font.SysFont('Arial', 24)

quiz_data = [
    {"q": "Which module handles random numbers?", "options": ["Math", "Random", "Sys", "OS"], "ans": "Random"},
    {"q": "What initializes an object?", "options": ["Function", "Loop", "Constructor", "Module"], "ans": "Constructor"},
    {"q": "What is Pygame used for?", "options": ["Data Science", "Web Dev", "Video Games", "AI"], "ans": "Video Games"},
    {"q": "Which block handles errors?", "options": ["Try/Except", "For/In", "If/Else", "Def"], "ans": "Try/Except"}
]
random.shuffle(quiz_data)

class Button:
    def __init__(self, text, x, y, w, h):
        self.text = text
        self.rect = pygame.Rect(x, y, w, h)
        self.color = GRAY

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)
        txt_surface = FONT.render(self.text, True, BLACK)
        screen.blit(txt_surface, (self.rect.x + 10, self.rect.y + 10))

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

def main():
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Python Topic Quiz")
    clock = pygame.time.Clock()
    
    current_q_idx = 0
    score = 0
    running = True
    game_over = False

    while running:
        screen.fill(WHITE)
        
        for event in pygame.event.get():
         if event.type == pygame.QUIT:                         
                running = False
            
            if (not game_over and event.type == pygame.MOUSEBUTTONDOWN):
                mouse_pos = event.pos

                q_item = quiz_data[current_q_idx]
                for i, option in enumerate(q_item["options"]):

                    btn_rect = pygame.Rect(50, 150 + (i * 70), 300, 50)
                    if btn_rect.collidepoint(mouse_pos):
                        if option == q_item["ans"]:
                            score += 1
                        current_q_idx += 1
                        if current_q_idx >= len(quiz_data):
                            game_over = True

        if game_over:
            end_text = FONT.render(f"Quiz Over! Final Score: {score}/{len(quiz_data)}", True, BLACK)
            screen.blit(end_text, (WIDTH//2 - 150, HEIGHT//2))
        else:
            q_item = quiz_data[current_q_idx]
            q_text = FONT.render(q_item["q"], True, BLACK)
            screen.blit(q_text, (50, 50))

            for i, option in enumerate(q_item["options"]):
                btn = Button(option, 50, 150 + (i * 70), 300, 50)
                btn.draw(screen)

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

