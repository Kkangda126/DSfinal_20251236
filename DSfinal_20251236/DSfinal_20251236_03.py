import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("문제 3")

clock = pygame.time.Clock() 

#사과 이미지 로드
apple_img = pygame.image.load("apple.png")
apple_img = pygame.transform.scale(apple_img, (40, 40))



class Player(pygame.sprite.Sprite):
  def __init__(self):
    super().__init__()
    self.image = pygame.image.load("dukbird.png")        
    self.image = pygame.transform.scale(self.image, (50, 50))  
    self.rect = self.image.get_rect()
    self.rect.center = (WIDTH // 2, HEIGHT // 2)
    self.speed = 3

  def update(self): 
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
      self.rect.x -= self.speed
    if keys[pygame.K_RIGHT]:
      self.rect.x += self.speed
    if keys[pygame.K_UP]:
      self.rect.y -= self.speed
    if keys[pygame.K_DOWN]:
      self.rect.y += self.speed

    self.rect.clamp_ip(screen.get_rect())


all_sprites = pygame.sprite.Group()   

player = Player()
all_sprites.add(player)



apples = []

apple_spawn_timer = 0
APPLE_SPAWN_INTERVAL = 30

score = 0
running = True
game_over = False

def spawn_apple():
  size = 40
  x = random.randint(0, WIDTH - size)
  y = -size
  vx = 0
  vy = random.randint(2, 4)      # 아래로 이동

  rect = pygame.Rect(x, y, size, size)
  apples.append({"rect": rect, "vx": vx, "vy": vy})   #리스트에 사과 추가


class Bullet(pygame.sprite.Sprite):
  pygame.draw.rect(screen, (0,0,0), (100, 100, 5, 20))
  size = 40
  x = random.randint(0, WIDTH - size)
  y = - size
  vx = 0
  vy = random.randint(2, 4)



while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False

    if event.type == pygame.KEYDOWN:
      if game_over and event.key == pygame.K_RETURN:
        game_over = False         #다시 플레이 가능
        score = 0                 #점수 초기화

        #플레이어 위치 초기화
        player.rect.center = (WIDTH // 2, HEIGHT // 2)

        #사과들 초기화(모두 제거)
        apples.clear()
        apple_spawn_timer = 0

  if not game_over:
    all_sprites.update()  

    #새로운 사과 생성
    apple_spawn_timer += 1
    if apple_spawn_timer >= APPLE_SPAWN_INTERVAL:
      apple_spawn_timer = 0
      spawn_apple()

    new_apples = []
    for apple in apples:
      rect = apple["rect"]
      vx = apple["vx"]
      vy = apple["vy"]

      rect.x += vx
      rect.y += vy

      #화면을 완전히 벗어난 사과는 버림
      if rect.right < 0 or rect.left > WIDTH or rect.bottom < 0 or rect.top > HEIGHT:
        continue

      #플레이어와 사과 충돌 처리
      if player.rect.colliderect(rect):
        score += 1
        print("사과 먹음!")
        # 먹힌 사과는 리스트에 다시 넣지 않음 (즉, 사라짐)
        continue

      new_apples.append(apple)

    apples = new_apples


  # ------------------ 그리기 ------------------
  screen.fill((170, 200, 255))  
  pygame.draw.rect(screen, (80, 170, 80), (0, HEIGHT - 60, WIDTH, 60))  # 땅

  #여러 개 사과를 모두 그리기
  for apple in apples:
    screen.blit(apple_img, apple["rect"])

  all_sprites.draw(screen)  # (Player + Enemy)

  # 점수 텍스트
  font = pygame.font.SysFont(None, 24)
  text = font.render(f"Score: {score}", True, (0, 0, 0))
  screen.blit(text, (10, 10))

  if game_over:
    over_text = font.render("GAME OVER (Press Enter)", True, (255, 0, 0))
    over_x = (WIDTH - over_text.get_width()) // 2  # 글씨 정중앙에 배치
    over_y = (HEIGHT - over_text.get_height()) // 2 
    screen.blit(over_text, (over_x, over_y))

  pygame.display.flip()
  clock.tick(60)

pygame.quit()