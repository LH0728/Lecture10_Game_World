from pico2d import load_image


class Grass:
    image = None
    def __init__(self, depth=0):
        if not Grass.image:
            Grass.image = load_image('grass.png')
        self.depth = depth

    def draw(self):
        if self.depth == 1:
            self.image.draw(400, 15)
        elif self.depth == 0:
            self.image.draw(400, 35)
    def update(self):
        pass
