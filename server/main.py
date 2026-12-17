"""
Server dasturi
dasturimga tushunsang "Coding Gigachad" ekansan
My English is very WELL ☻
"""

from socket import socket,AF_INET,SOCK_STREAM
from json import loads,dumps
from random import randint
from threading import Thread

with open('dat.txt','r') as fil:
    sett=list(map(lambda x:x[:x.find('#')].strip(),fil.read().split('\n')))

ADDR = "0.0.0.0"
PORT = int(sett[0])
MAX_PLAYERS = int(sett[1])
MSG_SIZE = 2048

# Setup server socket
s = socket(AF_INET, SOCK_STREAM)
s.bind((ADDR, PORT))
s.listen(MAX_PLAYERS)

players = {}


def generate_id(player_list: dict, max_players: int):
    while True:
        unique_id = str(randint(1, max_players))
        if unique_id not in player_list:
            return unique_id


def handle_messages(identifier: str):
    client_info = players[identifier]
    conn: socket.socket = client_info["socket"]
    username = client_info["username"]

    while True:
        try:
            msg = conn.recv(MSG_SIZE)
        except ConnectionResetError:
            break

        if not msg:
            break

        msg_decoded = msg.decode("utf8")

        try:
            left_bracket_index = msg_decoded.index("{")
            right_bracket_index = msg_decoded.index("}") + 1
            msg_decoded = msg_decoded[left_bracket_index:right_bracket_index]
        except ValueError:
            continue

        try:
            msg_json = loads(msg_decoded)
        except Exception as e:
            print(e)#Blyaaa
            continue

        if msg_json["object"] == "player":
            players[identifier]["position"] = msg_json["position"]
            players[identifier]["rotation"] = msg_json["rotation"]
            players[identifier]["health"] = msg_json["health"]

        # Tell other players about current player utilities
        for player_id in players:
            if player_id != identifier:
                # print(f'saying {player_id} about Me({players[identifier]})')
                player_info = players[player_id]
                player_conn: socket.socket = player_info["socket"]
                try:
                    player_conn.sendall(msg_decoded.encode("utf8"))
                except OSError:
                    pass

    # Tell other players about player leaving
    for player_id in players:
        if player_id != identifier:
            player_info = players[player_id]
            player_conn: socket.socket = player_info["socket"]
            try:
                player_conn.send(dumps({"id": identifier, "object": "player", "joined": False, "left": True}).encode("utf8"))
            except OSError:
                pass

    print(f"O'yinchi {username}, ID2 {identifier} o'yinni tark etdi...")
    del players[identifier]
    conn.close()


def main():
    print("Server Ishga Tushdi...")

    while True:
        # Accept new connection and assign unique ID
        conn, addr = s.accept()
        new_id = generate_id(players, MAX_PLAYERS)
        conn.send(new_id.encode("utf8"))
        username = conn.recv(MSG_SIZE).decode("utf8")
        new_player_info = {"socket": conn, "username": username, "position": (0, 99999, 0), "rotation": 0, "health": 100}

        playersL=tuple(players.keys())
        print('HH',len(playersL))
        # Tell existing players about new player
        c=0
        while len(players)!=c:
            player_id=playersL[c]
            if player_id != new_id:
                player_info = players[player_id]
                player_conn: socket.socket = player_info["socket"]
                try:
                    player_conn.send(dumps({
                        "id": new_id,
                        "object": "player",
                        "username": new_player_info["username"],
                        "position": new_player_info["position"],
                        "health": new_player_info["health"],
                        "joined": True,
                        "left": False
                    }).encode("utf8"))
                except OSError:
                    pass
            c+=1
        
        # Tell new player about existing players
        c=0
        while len(players)!=c:
            player_id=playersL[c]
            if player_id != new_id:
                player_info = players[player_id]
                # print(f'Telling {new_id} about',player_id)
                try:
                    conn.sendall(dumps({
                        "id": player_id,
                        "object": "player",
                        "username": player_info["username"],
                        "position": player_info["position"],
                        "health": player_info["health"],
                        "joined": True,
                        "left": False
                    }).encode("utf8"))
                    conn.recv(MSG_SIZE)
                except OSError:
                    pass
            c+=1

        # Add new player to players list, effectively allowing it to receive messages from other players
        players[new_id] = new_player_info
        # print("O'yinchilar ro'yxati:",players)
        # Start thread to receive messages from client
        msg_thread = Thread(target=handle_messages, args=(new_id,), daemon=True)
        msg_thread.start()

        print(f"Kirish {addr}, ID: {new_id}...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
    except SystemExit:
        pass
    finally:
        print("Exiting")
        s.close()