from onemod import Vec3, Entity, time, destroy
from math import cos, sin, radians
from enemy import Enemy

class Bullet(Entity):
    kills='0'
    net=None
    def __init__(self, position: Vec3, direction: float, x_direction: float, network, damage, slave=False):
        speed = 70
        dir_rad = radians(direction)
        x_dir_rad = radians(x_direction)

        self.velocity = Vec3(
            sin(dir_rad) * cos(x_dir_rad),
            sin(x_dir_rad),
            cos(dir_rad) * cos(x_dir_rad)
        ) * speed

        super().__init__(
            position=position + self.velocity / speed,
            model="sphere",
            collider="box",
            scale=0.05
        )

        self.damage = damage
        self.direction = direction
        self.x_direction = x_direction
        self.slave = slave
        self.network = network

    def update(self):
        self.position += self.velocity * time.dt
        hit_info = self.intersects()

        if hit_info.hit:
            if not self.slave:
                for entity in hit_info.entities:
                    if isinstance(entity, Enemy):
                        entity.health -= self.damage
                        self.network.send_health(entity.id,entity.health)
                        if entity.health <= 0:destroy(entity);Bullet.kills=str(int(Bullet.kills)+1);Bullet.net.send_health(entity.id,-200)
            destroy(self)