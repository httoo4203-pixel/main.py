import pygame
import random
import math

# 1. Initialize
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Thuta's Final Galaxy Defense")

# 2. Assets Loading
try:
    bg = pygame.image.load("background.png")
    player_img = pygame.image.load("player.png")
    enemy_img = pygame.image.load("enemy.png")
    bullet_img = pygame.image.load("bullet.png")
    
    # Resize Images
    player_img = pygame.transform.scale(player_img, (64, 64))
    enemy_img = pygame.transform.scale(enemy_img, (50, 50))
    bullet_img = pygame.transform.scale(bullet_img, (16, 32))
except:
    print("Error: ပုံတွေ Folder ထဲမှာ မရှိဘူး ဖြစ်နေတယ်!")

# 3. Game Logic & Variables
def game_main():
    playerX, playerY = 370, 480
    playerX_change = 0
    
    enemyX = [random.randint(0, 735) for _ in range(6)]
    enemyY = [random.randint(50, 150) for _ in range(6)]
    enemyY_change = 40
    enemy_speed = 3
    
    bulletX, bulletY = 0, 480
    bullet_state = "ready"
    
    score = 0
    font = pygame.font.SysFont("Arial", 32, bold=True)
    game_over = False

    running = True
    while running:
        screen.blit(bg, (0, 0))
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT: playerX_change = -6
                if event.key == pygame.K_RIGHT: playerX_change = 6
                if event.key == pygame.K_SPACE and bullet_state == "ready":
                    bulletX = playerX + 24
                    bullet_state = "fire"
                if event.key == pygame.K_r and game_over:
                    game_main() # Restart Game

            if event.type == pygame.KEYUP:
                if event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
                    playerX_change = 0

        if not game_over:
            # Player Move
            playerX += playerX_change
            playerX = max(0, min(playerX, 736))

            # Enemies Move
            for i in range(6):
                if enemyY[i] > 440:
                    game_over = True
                    break
                
                enemyX[i] += enemy_speed
                if enemyX[i] <= 0 or enemyX[i] >= 750:
                    enemy_speed = -enemy_speed
                    enemyY[i] += enemyY_change
                
                # Collision
                dist = math.sqrt((enemyX[i]-bulletX)**2 + (enemyY[i]-bulletY)**2)
                if dist < 27:
                    bulletY = 480
                    bullet_state = "ready"
                    score += 10
                    enemyX[i], enemyY[i] = random.randint(0, 735), random.randint(50, 150)

                screen.blit(enemy_img, (enemyX[i], enemyY[i]))

            # Bullet Move
            if bullet_state == "fire":
                screen.blit(bullet_img, (bulletX, bulletY))
                bulletY -= 12
                if bulletY <= 0:
                    bullet_state = "ready"
                    bulletY = 480

            screen.blit(player_img, (playerX, playerY))
            score_text = font.render(f"Score: {score}", True, (255, 255, 255))
            screen.blit(score_text, (10, 10))
        else:
            msg = font.render("MISSION FAILED! Press 'R' to Restart", True, (255, 0, 0))
            screen.blit(msg, (150, 280))

        pygame.display.update()
        pygame.time.Clock().tick(60)

game_main()