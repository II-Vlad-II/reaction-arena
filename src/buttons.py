import pygame

def init_controllers():
    pygame.joystick.init()
    p1 = pygame.joystick.Joystick(0)
    p1.init()
    p2 = pygame.joystick.Joystick(1)
    p2.init()
    return p1, p2

def get_pressed_button(joystick):
    for i in range(joystick.get_numbuttons()):
        if joystick.get_button(i):
            return i
    return None

def wait_for_ready(p1, p2):
    p1_ready = False
    p2_ready = False
    print("Waiting for both players to press white button...")
    pygame.event.clear()
    while not (p1_ready and p2_ready):
        for event in pygame.event.get():
            if event.type == pygame.JOYBUTTONDOWN:
                if event.joy == 0 and event.button == 0:
                    p1_ready = True
                    print("Player 1 ready")
                if event.joy == 1 and event.button == 0:
                    p2_ready = True
                    print("Player 2 ready")
        pygame.time.wait(50)
    print("Both players ready, starting game")
    pygame.event.clear()
