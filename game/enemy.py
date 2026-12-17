from onemod import Entity, Vec3, color, Text, Vec2, destroy

class Enemy(Entity):
    def __init__(self, position: Vec3, identifier: str, username: str):
        super().__init__(
            position=position,
            model="cube",
            origin_y=-0.5,
            collider="box",
            scale=Vec3(1, 2, 1)
        )

        # self.gun = Entity(
        #     parent=self,
        #     position=Vec3(0.55, 0.5, 0.6),
        #     scale=Vec3(0.1, 0.1, 0.2),
        #     model="assets/rifle.obj",
        #     texture="assets/level.png",
        #     color=color.color(0, 0, 0.4)
        # )
        self.gun = Entity(
            parent=self,
            position=Vec3(0.55, 0.5, 0.6),
            scale=Vec3(1,.6,.6),
            rotation=Vec3(0, 261, -4),
            model="assets/thompson/scene.gltf",
            color=color.color(0, 0, 0.4)
        )

        self.name_tag = Text(
            parent=self,
            text=username,
            position=Vec3(0, 1.3, 0),
            scale=Vec2(7, 5),
            billboard=True,
            origin=Vec2(0, 0),
            color=color.red
        )

        self.health = 100
        self.id = identifier
        self.username = username

    def update(self):
        try:
            color_saturation = 1 - self.health / 100
        except AttributeError:
            self.health = 100
            color_saturation = 1 - self.health / 100

        self.color = color.color(0, color_saturation, 1)

        # if held_keys['4']:self.gun.rotation_y+=1
        # elif held_keys['6']:self.gun.rotation_y-=1
        # elif held_keys['7']:self.gun.rotation_x+=1
        # elif held_keys['9']:self.gun.rotation_x-=1
        # elif held_keys['8']:self.gun.rotation_z-=1
        # elif held_keys['2']:self.gun.rotation_z+=1
        # elif held_keys['enter']:print(self.gun.rotation)