from pico2d import *
import random

class Grass:
    # 생성자 함수 초기화 수행
    def __init__(self):
        # grass 객체의 속성을 정의하고 초기화
        self.image = load_image('grass.png')

    def draw(self):
        self.image.draw(400,30)
        pass

    def update(self):
        pass



class Boy:
    def __init__(self):
        self.image = load_image('run_animation.png')
        self.x = random.randrange(100,700)
        self.frame = random.randrange(0,7)
    def draw(self):
        self.image.clip_draw(self.frame * 100,0,100,100,self.x,90)
    def update(self):
        self.x += 5
        self.frame = (self.frame +1) % 8


class Big_Ball:
    def __init__(self):
        self.image = load_image('ball41x41.png')
        self.x = random.randrange(50,750)
        self.y = 599
        self.speed = random.randrange(200, 1200)
    def draw(self):
        self.image.clip_draw(0,0,43,43,self.x,self.y)
    def update(self):
        self.y -= self.speed*0.01
        if (self.y < 70):
            self.y = 70


class Small_Ball:
    def __init__(self):
        self.image = load_image('ball21x21.png')
        self.x = random.randrange(50,750)
        self.y = 599
        self.speed = random.randrange(200, 1200)
    def draw(self):
        self.image.clip_draw(0,0,23,23,self.x,self.y)
    def update(self):
        self.y -= self.speed*0.01
        if (self.y < 60):
            self.y = 60


def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False



def reset_world():
    global running
    global world # world list - 모든 객체들을 가지고 있는 리스트

    running = True
    world = [] # 객체가 하나도 없는 월드

    grass = Grass()
    world.append(grass)

    team = [Boy() for i in range(11)]
    world += team

    random_num = random.randint(0,20)
    ball = [Big_Ball() for i in range(random_num)]
    world += ball
    ball = [Small_Ball() for i in range(20 - random_num)]
    world += ball


# 게임 로직
def update_world():
    for game_object in world:
        game_object.update()



def render_world():
    # 월드에 객체들을 그린다.
    clear_canvas()
    for game_object in world:
        game_object.draw()
    update_canvas()
    pass



open_canvas()

reset_world()

while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)

close_canvas()
