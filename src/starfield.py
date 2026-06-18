import pygame
import random

class Starfield:
    def __init__(self, width, height, num_stars=150):
        self.width = width
        self.height = height
        self.stars = []
        
        for _ in range(num_stars):
            x = random.randint(0, width)
            y = random.randint(0, height)
            speed = random.uniform(0.5, 2.5)
            size = random.randint(1, 3)
            color = random.choice([
                (255, 255, 255),
                (200, 220, 255),
                (255, 240, 200),
                (180, 200, 255)
            ])
            self.stars.append({
                'x': x,
                'y': y,
                'speed': speed,
                'size': size,
                'color': color,
                'direction': random.choice([-1, 1])
            })

    def update(self):
        for star in self.stars:
            star['x'] += star['speed'] * star['direction']
            if star['x'] < 0:
                star['x'] = self.width
            elif star['x'] > self.width:
                star['x'] = 0

    def draw(self, screen):
        for star in self.stars:
            pygame.draw.circle(screen, star['color'], (int(star['x']), int(star['y'])), star['size'])
