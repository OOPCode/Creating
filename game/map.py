from onemod import Entity,distance
from os import startfile
from random import choice
poss=((-28, 4, -61),(6.5, 4, 53),(31, 14, 37),(-50, 9, -10),(-1, 50, -50),(1, 50, 50))
class JumpPad(Entity):
    def __init__(self, player, model = "jumppad.obj", position = (0, 0, 0), level = None, scale = 3, **kwargs):
        super().__init__(
            model = model,
            texture = "level",
            position = position,
            scale = scale,
            **kwargs
        )
        self.player = player
        self.level = level

    def input(self, key):
        if distance(self, self.player) < 4:
            if key=='1':self.player.position=poss[0]
            elif key == '2':self.player.position=poss[1]
            elif key == '3':self.player.position=poss[2]
            elif key == '4':self.player.position=poss[3]
            elif key == '5':self.player.position=poss[4]
            elif key == '6':self.player.position=poss[5]

class FloatingIslands(Entity):
    def __init__(self, player, **kwargs):
        self.player=player
        super().__init__(
            model = "floatingislands.obj",
            texture = "level.png", 
            collider = "mesh",
            **kwargs
        )
        for i in poss:JumpPad(player,position = i, rotation_y = 30, level = self)
    def update(self):
        if self.player.y<-400:startfile('H.py');exit(0)