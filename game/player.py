from onemod import Vec3, color, camera, Vec2, Entity, Text,held_keys
from Open3D.prefabs.first_person_controller import FirstPersonController

class Player(FirstPersonController):
    def __init__(self, position: Vec3):
        self.stjump_H=2.6
        self.stjump_D=0.5
        self.stspeed=8
        super().__init__(
            position=position,
            model="cube",
            jump_height=self.stjump_H,
            jump_duration=self.stjump_D,
            origin_y=-2,
            collider="box",
            speed=self.stspeed
        )
        self.cursor.color = color.rgb(255, 0, 122)

        # self.gun = Entity(
        #     parent=camera.ui,
        #     position=Vec2(0.6, -0.5),
        #     scale=Vec3(0.1, 0.2, 0.65),
        #     rotation=Vec3(-4, -5, -5),
        #     model="assets/rifle.obj",
        #     texture="assets/level.png",
        #     color=color.color(0, 0, .6)
        # )
        self.gun = Entity(
            parent=camera.ui,
            position=Vec2(.6, -.5),
            scale=Vec3(.6),
            rotation=Vec3(0, 224, -27),
            model="assets/thompson/scene.gltf",
        )
        

        self.KillC = Text(
            parent=camera.ui,
            color=color.rgb(255, 0, 0),
            position=Vec2(0.75, 0.45),
            scale=Vec2(5, 3),
            origin=Vec2(0, 0),
            text="0"
        )
        
        self.healthbar_pos = Vec2(0, 0.45)
        self.healthbar_size = Vec2(0.8, 0.04)
        self.healthbar_bg = Entity(
            parent=camera.ui,
            model="quad",
            color=color.rgb(255, 0, 0),
            position=self.healthbar_pos,
            scale=self.healthbar_size
        )
        self.healthbar = Entity(
            parent=camera.ui,
            model="quad",
            color=color.rgb(0, 255, 0),
            position=self.healthbar_pos,
            scale=self.healthbar_size
        )

        self.health = 100
        # self.gravity=0
    def update(self):
        self.healthbar.scale_x = self.health / 100 * self.healthbar_size.x
        if self.health >= 0:super().update()
        ##
        # if held_keys['space']:self.y+=0.4
        # elif held_keys['shift']:self.y-=0.4
        
        # if held_keys['4']:self.gun.rotation_y+=1
        # elif held_keys['6']:self.gun.rotation_y-=1
        # elif held_keys['7']:self.gun.rotation_x+=1
        # elif held_keys['9']:self.gun.rotation_x-=1
        # elif held_keys['8']:self.gun.rotation_z-=1
        # elif held_keys['2']:self.gun.rotation_z+=1
        # elif held_keys['enter']:print(self.gun.rotation)