import pygame
import math
import time

BLACK  = (0, 0, 0)
WHITE  = (255, 255, 255)
RED    = (255, 30, 60)
BLUE   = (30, 120, 255)
GREEN  = (0, 255, 120)
YELLOW = (255, 240, 0)
GREY   = (30, 30, 30)
DARK   = (5, 5, 10)
CYAN   = (0, 255, 255)
MAGENTA = (255, 0, 200)

P1_BUTTONS = [
    (500, 1030),
    (800, 1030),
    (800, 790),
    (500, 790),
]

P2_BUTTONS = [
    (1660, 900),
    (1910, 750),
    (2160, 900),
    (1910, 1050),
]

BUTTON_RADIUS = 85

P1_BUTTON_COLORS = [
    (255, 30, 60),
    (255, 240, 0),
    (30, 120, 255),
    (0, 255, 120),
]

P2_BUTTON_COLORS = [
    (255, 30, 60),
    (255, 240, 0),
    (30, 120, 255),
    (0, 255, 120),
]

COLOR_NAMES = ["RED", "YELLOW", "BLUE", "GREEN"]

def init_screen(width, height):
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Reaction Arena")
    return screen

def init_fonts():
    return {
        "huge":  pygame.font.SysFont("DejaVu Sans", 150, bold=True),
        "large": pygame.font.SysFont("DejaVu Sans", 100, bold=True),
        "mid":   pygame.font.SysFont("DejaVu Sans", 70, bold=True),
        "small": pygame.font.SysFont("DejaVu Sans", 45, bold=True),
        "tiny":  pygame.font.SysFont("DejaVu Sans", 28, bold=True),
    }

def draw_neon_text(screen, font, text, color, x, y):
    glow1 = (color[0]//6, color[1]//6, color[2]//6)
    glow2 = (color[0]//3, color[1]//3, color[2]//3)
    for dx, dy in [(-4,-4),(4,-4),(-4,4),(4,4),(0,-5),(0,5),(-5,0),(5,0)]:
        g = font.render(text, True, glow1)
        screen.blit(g, (x+dx, y+dy))
    for dx, dy in [(-2,-2),(2,-2),(-2,2),(2,2),(0,-2),(0,2),(-2,0),(2,0)]:
        g = font.render(text, True, glow2)
        screen.blit(g, (x+dx, y+dy))
    bright = (min(255,color[0]+80), min(255,color[1]+80), min(255,color[2]+80))
    txt = font.render(text, True, bright)
    screen.blit(txt, (x, y))

def draw_neon_text_center(screen, font, text, color, cx, cy):
    size = font.size(text)
    x = cx - size[0]//2
    y = cy - size[1]//2
    draw_neon_text(screen, font, text, color, x, y)

def draw_background(screen, width, height):
    screen.fill(DARK)
    for i in range(0, height, 80):
        pygame.draw.line(screen, (15, 15, 30), (0, i), (width, i), 1)
    for i in range(0, width, 80):
        pygame.draw.line(screen, (15, 15, 30), (i, 0), (i, height), 1)

def draw_player_labels(screen, fonts, width):
    pass

def draw_neon_circle(screen, color, center, radius, width=3):
    pygame.draw.circle(screen, color, center, radius, width)
    glow = pygame.Surface((radius*2+20, radius*2+20), pygame.SRCALPHA)
    glow_color = (color[0], color[1], color[2], 25)
    pygame.draw.circle(glow, glow_color, (radius+10, radius+10), radius+8, width+6)
    screen.blit(glow, (center[0]-radius-10, center[1]-radius-10))

def draw_button(screen, fonts, pos, color, active=False, ring_pct=1.0):
    x, y = pos
    if active:
        fill_radius = max(5, int(BUTTON_RADIUS * ring_pct))
        glow_size = int(fill_radius * 2.5)
        glow = pygame.Surface((glow_size*2, glow_size*2), pygame.SRCALPHA)
        pulse = abs(math.sin(time.time() * 8)) * 40 + 20
        glow_color = (color[0], color[1], color[2], int(pulse))
        pygame.draw.circle(glow, glow_color, (glow_size, glow_size), glow_size)
        screen.blit(glow, (x - glow_size, y - glow_size))
        pygame.draw.circle(screen, color, (x, y), fill_radius)
        if ring_pct > 0:
            ring_radius = max(fill_radius + 3, int(BUTTON_RADIUS + 5 + (120 * ring_pct)))
            draw_neon_circle(screen, color, (x, y), ring_radius, 3)
        draw_neon_circle(screen, WHITE, (x, y), fill_radius + 3, 2)
    else:
        dark_color = (color[0]//6, color[1]//6, color[2]//6)
        pygame.draw.circle(screen, dark_color, (x, y), BUTTON_RADIUS)
        pygame.draw.circle(screen, (color[0]//3, color[1]//3, color[2]//3), (x, y), BUTTON_RADIUS, 2)

def draw_all_buttons(screen, fonts, p1_active=-1, p2_active=-1, ring_pct=1.0, ring_pct2=None):
    if ring_pct2 is None:
        ring_pct2 = ring_pct
    for i, pos in enumerate(P1_BUTTONS):
        color = P1_BUTTON_COLORS[i]
        draw_button(screen, fonts, pos, color, active=(i+1 == p1_active), ring_pct=ring_pct)
        name = fonts["tiny"].render(COLOR_NAMES[i], True, color if (i+1 == p1_active) else (color[0]//3, color[1]//3, color[2]//3))
        screen.blit(name, (pos[0] - name.get_width()//2, pos[1] + BUTTON_RADIUS + 25))
    for i, pos in enumerate(P2_BUTTONS):
        color = P2_BUTTON_COLORS[i]
        draw_button(screen, fonts, pos, color, active=(i+1 == p2_active), ring_pct=ring_pct2)
        name = fonts["tiny"].render(COLOR_NAMES[i], True, color if (i+1 == p2_active) else (color[0]//3, color[1]//3, color[2]//3))
        screen.blit(name, (pos[0] - name.get_width()//2, pos[1] + BUTTON_RADIUS + 25))

def draw_panel(screen, x, y, w, h, color):
    panel = pygame.Surface((w, h), pygame.SRCALPHA)
    panel.fill((10, 10, 25, 200))
    screen.blit(panel, (x, y))
    pygame.draw.rect(screen, color, (x, y, w, h), 3, border_radius=15)
    glow = pygame.Surface((w+12, h+12), pygame.SRCALPHA)
    pygame.draw.rect(glow, (color[0], color[1], color[2], 40), (0, 0, w+12, h+12), 8, border_radius=18)
    screen.blit(glow, (x-6, y-6))

def draw_scores(screen, fonts, p1_score, p2_score, p1_mult, p2_mult, width):
    PANEL_W = 520
    PANEL_H = 170

    # Player 1 panel - left
    draw_panel(screen, 40, 40, PANEL_W, PANEL_H, BLUE)
    draw_neon_text(screen, fonts["small"], "PLAYER 1", BLUE, 70, 65)
    draw_neon_text(screen, fonts["mid"], str(p1_score), WHITE, 70, 120)
    if p1_mult > 1.0:
        draw_neon_text(screen, fonts["small"], "x" + str(round(p1_mult, 1)), YELLOW, PANEL_W - 80, 120)

    # Player 2 panel - right
    px = width - PANEL_W - 40
    draw_panel(screen, px, 40, PANEL_W, PANEL_H, RED)
    draw_neon_text(screen, fonts["small"], "PLAYER 2", RED, px + 30, 65)
    draw_neon_text(screen, fonts["mid"], str(p2_score), WHITE, px + 30, 120)
    if p2_mult > 1.0:
        draw_neon_text(screen, fonts["small"], "x" + str(round(p2_mult, 1)), YELLOW, px + PANEL_W - 110, 120)

def screen_flash(screen, color, width, height):
    flash = pygame.Surface((width, height), pygame.SRCALPHA)
    for alpha in [120, 80, 40, 20]:
        flash.fill((color[0], color[1], color[2], alpha))
        screen.blit(flash, (0, 0))
        pygame.display.flip()
        pygame.time.wait(40)

def expanding_rings(screen, color, cx, cy, width, height):
    for r in range(50, 500, 40):
        draw_background(screen, width, height)
        for ring in range(0, r, 40):
            alpha = max(10, 80 - ring)
            ring_surf = pygame.Surface((width, height), pygame.SRCALPHA)
            pygame.draw.circle(ring_surf, (color[0], color[1], color[2], alpha), (cx, cy), ring, 4)
            screen.blit(ring_surf, (0, 0))
        pygame.display.flip()
        pygame.time.wait(20)

def particle_burst(screen, color, cx, cy, width, height):
    import random
    particles = []
    for i in range(30):
        angle = random.uniform(0, 6.28)
        speed = random.uniform(3, 12)
        import math
        dx = math.cos(angle) * speed
        dy = math.sin(angle) * speed
        size = random.randint(3, 8)
        particles.append([float(cx), float(cy), dx, dy, size, 255])
    for frame in range(25):
        overlay = pygame.Surface((width, height), pygame.SRCALPHA)
        for p in particles:
            p[0] += p[2]
            p[1] += p[3]
            p[5] = max(0, p[5] - 10)
            if p[5] > 0:
                pygame.draw.circle(overlay, (color[0], color[1], color[2], int(p[5])),
                                  (int(p[0]), int(p[1])), p[4])
        screen.blit(overlay, (0, 0))
        pygame.display.flip()
        pygame.time.wait(25)
