from pico2d import load_image
from game_world import remove_object
class Ball:
    image=None
    def __init__(self, x=400, y=300, velocity=1):
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')
        self.x = x
        self.y = y
        self.velocity = velocity


    def update(self):
        self.x += self.velocity
        #화면넘어가면 지우기
        if self.x > 800-25 or self.x<25:
            remove_object(self)

    def draw(self):
        self.image.draw(self.x, self.y)