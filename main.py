import pygame
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys
from shot import Shot


def main():
    print("Starting Asteroids with pygame version:", pygame.version.ver)
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    fps = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers =( updatable, drawable)
    player = Player(SCREEN_WIDTH/ 2 , SCREEN_HEIGHT / 2)
    asteroids=pygame.sprite.Group()
    Asteroid.containers = (asteroids,drawable,updatable)
    AsteroidField.containers = (updatable)
    Asteroidfield = AsteroidField()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable,updatable)
    


   



    
    
    
    
    
    while True:
        dt = fps.tick(60)/1000
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                
                return
        updatable.update(dt)
        for ast in asteroids:
            if ast.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        screen.fill("black")     
        for thing in drawable:
            
            thing.draw(screen)
        for ast in asteroids:
            for shot in shots:
                if ast.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    ast.split()
        pygame.display.flip()
            
           
        
        
       
        
        
        
        
       
        
        

    


if __name__ == "__main__":
    main()
