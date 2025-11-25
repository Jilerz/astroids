import pygame
import sys
from constants import *
from logger import log_state
from player import Player
from asteroid import Asteroid
from AsteroidField import AsteroidField
from logger import log_event
from shot import Shot


def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    AsteroidField.containers = (updatable)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    Shot.containers = (shots, updatable, drawable)
    asteroidfield = AsteroidField()
    player = Player(x = SCREEN_WIDTH / 2,y = SCREEN_HEIGHT / 2 )
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = clock.tick(60) / 1000
        updatable.update(dt)
        player.shot_cooldown -= dt
        for roid in asteroids:
            if roid.collides_with(player) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for asteroid in asteroids:
            for bullet in shots:
                if asteroid.collides_with(bullet) == True:
                    log_event("asteroid_shot")
                    asteroid.split()
                    pygame.sprite.Sprite.kill(bullet)
                    pygame.sprite.Sprite.kill(asteroid)

        

        screen.fill("black")
        for unit in drawable:
            unit.draw(screen)
        pygame.display.flip()
        log_state()
       
        
        
if __name__ == "__main__":
    main()
