from threading import Thread
from onemod import window, Ursina, held_keys, destroy, Vec3, application, Sky
from network import Network
from os import startfile

from player import Player
from enemy import Enemy
from bullet import Bullet
from random import choice
import map as mmp
from scene_lighting import SceneLighting
from time import sleep

bufbul=0
with open('dat.txt','r') as fil:
    sett=list(map(lambda x:x[:x.find('#')].strip(),fil.read().split('\n')))
    server_addr,server_port = sett[0].split(':')
username = str(sett[6])
def netw():
    while True:
        n = Network(server_addr, int(server_port), username)
        n.settimeout(5)

        error_occurred = False

        try:n.connect()
        except:print("Nimadir Xato (Senda !, Dastur emas)");error_occurred=True
        finally:
            n.settimeout(None)

        if not error_occurred:
            return n
n=netw()
Bullet.net=n

app = Ursina(title=f"H({username}) Created By BehrzZO")
window.borderless = False
window.exit_button.visible = False
window.fullscreen = int(sett[2])
window.borderless = False
window.cog_button.disable()
window.collider_counter.disable()
window.entity_counter.disable()
window.fps_counter.disable()
window.exit_button.disable()
application.development_mode=False
application.log_level=None


sky = Sky(texture='sky')
plps=list(choice(mmp.poss))
player = Player(plps)
if int(sett[1].strip()):scene_lighting = SceneLighting(ursina = app, player = player, sun_direction = (-0.7, -0.9, 0.5), shadow_resolution = 4096, sky_texture = "sky")
prev_pos = player.world_position
prev_dir = player.world_rotation_y
enemies = []
player.position=Vec3(plps[0],plps[1]+20,plps[2])
mmp.FloatingIslands(player, enabled = True)

def receive(n):
    while True:
        try:
            info = n.receive_info()
        except Exception as e:
            print(e)#Not my problem
            continue

        if not info:
            print("Serverni o'ldirishdi")
            exit(0)

        if info["object"] == "player":
            enemy_id = info["id"]

            if info["joined"]:
                # print("O'yinchi qo'shildi (Menda)",enemy_id)
                new_enemy = Enemy(Vec3(*info["position"]), enemy_id, info["username"])
                new_enemy.health = info["health"]
                enemies.append(new_enemy)
                continue

            enemy = None

            for e in enemies:
                if e.id == enemy_id:
                    enemy = e
                    break

            if not enemy:
                continue

            if info["left"]:#Supurish o'lsa
                # print("o'yinchi ketdi (Menda)")
                enemies.remove(enemy)
                destroy(enemy)
                continue

            enemy.world_position = Vec3(*info["position"])#O'yinchi harakatini o'zimda aks ettirish
            enemy.rotation_y = info["rotation"]

        elif info["object"] == "bullet":
            b_pos = Vec3(*info["position"])
            b_dir = info["direction"]
            b_x_dir = info["x_direction"]
            b_damage = info["damage"]
            new_bullet = Bullet(b_pos, b_dir, b_x_dir, n, b_damage, slave=True)
            destroy(new_bullet, delay=2)

        elif info["object"] == "health_update":
            enemy_id = info["id"]
            enemy = None
            if enemy_id == n.id:
                # print("O'q yedim yoki Jon to'lyapti")
                enemy = player
            else:
                for e in enemies:
                    if e.id == enemy_id:
                        enemy = e
                        break

            if not enemy:continue

            enemy.health = info["health"]

def update():
    global bufbul
    if player.health < 80 and player.health > 10:
        player.health+=float(sett[3])
        if int(player.health)%5==0:n.send_health(n.id,int(player.health))
    if player.health > 0:
        global prev_pos, prev_dir

        if prev_pos != player.world_position or prev_dir != player.world_rotation_y:
            n.send_player(player)

        prev_pos = player.world_position
        prev_dir = player.world_rotation_y
    else:startfile('H.py');exit(0)
    if held_keys['left mouse']:bufbul+=1
    if held_keys['f5']:startfile('H.py');exit(0)
    elif held_keys['escape']:exit(0)

def sb(y):
    global bufbul
    demage = int(sett[4].strip())
    while True:
        if player.KillC.text!=Bullet.kills:
            player.KillC.text=Bullet.kills
        if bufbul>0:
            b_pos = player.position + Vec3(0, 2, 0)
            bullet = Bullet(b_pos, player.world_rotation_y, -player.camera_pivot.world_rotation_x, n, damage=demage)
            n.send_bullet(bullet,bufbul)
            destroy(bullet, delay=2)
            bufbul = 0
        sleep(y)#axborotni iloji boricha kechroq yetkazish

def main():
    msg_thread = Thread(target=receive, daemon=True,args=(n,))
    msg_thread.start()
    send_bull = Thread(target=sb, daemon=True,args=(float(sett[5].strip()),))
    send_bull.start()
    app.run()

if __name__ == "__main__":
    main()