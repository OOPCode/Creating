from socket import socket, AF_INET, SOCK_STREAM, error
import json

from player import Player
from bullet import Bullet


class Network:
    def __init__(self, server_addr: str, server_port: int, username: str):
        self.client = socket(AF_INET, SOCK_STREAM)
        self.addr = server_addr
        self.port = server_port
        self.username = username
        self.recv_size = 2048
        self.id = 0
        self.lastuphealth=None

    def settimeout(self, value):
        self.client.settimeout(value)

    def connect(self):
        """
        Connect to the server and get a unique identifier
        """

        self.client.connect((self.addr, self.port))
        self.id = self.client.recv(self.recv_size).decode("utf8")
        self.client.send(self.username.encode("utf8"))
        # print('Meni IDim:',self.id)

    def receive_info(self):
        try:
            msg = self.client.recv(self.recv_size)
        except error as e:
            print(e)

        if not msg:
            return None

        msg_decoded = msg.decode("utf8")

        left_bracket_index = msg_decoded.index("{")
        right_bracket_index = msg_decoded.index("}") + 1
        msg_decoded = msg_decoded[left_bracket_index:right_bracket_index]

        msg_json = json.loads(msg_decoded)
        self.client.send(b'?')
        return msg_json

    def send_player(self, player: Player):
        player_info = {
            "object": "player",
            "id": self.id,
            "position": (player.world_x, player.world_y, player.world_z),
            "rotation": player.rotation_y,
            "health": player.health,
            "joined": False,
            "left": False
        }
        player_info_encoded = json.dumps(player_info).encode("utf8")

        try:
            self.client.send(player_info_encoded)
        except error as e:
            print(e)

    def send_bullet(self, bullet: Bullet,soni:int):
        bullet_info = {
            "object": "bullet",
            "position": (bullet.world_x, bullet.world_y, bullet.world_z),
            "damage": bullet.damage*soni,
            "direction": bullet.direction,
            "x_direction": bullet.x_direction
        }

        bullet_info_encoded = json.dumps(bullet_info).encode("utf8")

        try:
            self.client.send(bullet_info_encoded)
        except error as e:
            print(e)

    def send_health(self, pl_id, pl_health):
        if pl_id==self.id:
            if self.lastuphealth!=pl_health:self.lastuphealth=pl_health
            else:return 0
        health_info = {
            "object": "health_update",
            "id": pl_id,
            "health": pl_health
        }
        health_info_encoded = json.dumps(health_info).encode("utf8")
        
        try:
            self.client.send(health_info_encoded)
        except error as e:
            print(e)