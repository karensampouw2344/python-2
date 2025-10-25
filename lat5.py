
import random
import json
import os
import time

HIGHSCORE_FILE = "emoji_dungeon_highscore.json"

# ---------- Data ----------
MONSTERS = [
    {"name": "Grumpy Tofu", "emoji": "🧊", "hp": 6, "atk": 2, "flavor": "kelihatan dingin tapi lembut di dalam"},
    {"name": "Sassy Cat", "emoji": "😼", "hp": 5, "atk": 3, "flavor": "nabrak pakai tatapan death stare"},
    {"name": "Bubble Slime", "emoji": "🫧", "hp": 4, "atk": 1, "flavor": "meletup-letup nyengir"},
    {"name": "Laptop Goblin", "emoji": "💻", "hp": 7, "atk": 2, "flavor": "ngoding semalaman, lemes tapi berbahaya"},
    {"name": "Cupid Duck", "emoji": "🦆💘", "hp": 3, "atk": 4, "flavor": "nembak arrow of awkward compliments"}
]

ACTIONS = ["attack", "special", "heal", "run"]

# ---------- Utilities ----------
def slow_print(s, delay=0.01):
    for ch in s:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()

def load_highscore():
    if not os.path.exists(HIGHSCORE_FILE):
        return {"name": None, "score": 0}
    try:
        with open(HIGHSCORE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {"name": None, "score": 0}

def save_highscore(name, score):
    data = {"name": name, "score": score}
    with open(HIGHSCORE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f)

# ---------- Player & Enemy ----------
class Entity:
    def __init__(self, name, hp, atk, emoji="🙂"):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.atk = atk
        self.emoji = emoji

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, d):
        self.hp -= d
        if self.hp < 0:
            self.hp = 0

# ---------- Game ----------
def create_player(name="Adventurer"):
    return Entity(name=name, hp=12, atk=3, emoji="🧑‍🚀")

def create_random_monster(turn):
    base = random.choice(MONSTERS)
    # scale slightly with turn
    hp = base["hp"] + turn // 3
    atk = base["atk"] + (turn // 5)
    m = Entity(name=base["name"], hp=hp, atk=atk, emoji=base["emoji"])
    m.flavor = base["flavor"]
    return m

def print_status(player, monster):
    print(f"\n{player.emoji}  {player.name}: {player.hp}/{player.max_hp} HP    vs    {monster.emoji}  {monster.name}: {monster.hp}/{monster.max_hp} HP")

def player_turn(player, monster, potions, turn):
    print("\nPilih aksi:")
    print("1) Attack — serang biasa")
    print("2) Special — probabilitas sukses, damage besar (cooldown ringan)")
    print(f"3) Heal — pakai potion ({potions} tersisa)")
    print("4) Run — coba kabur (gagal kadang bikin monster free hit)")

    choice = input("> ").strip()
    if choice == "1" or choice.lower().startswith("a"):
        dmg = random.randint(player.atk - 1, player.atk + 2)
        monster.take_damage(dmg)
        slow_print(f"\nKamu menyerang {monster.name} dan memberi {dmg} damage! 💥", 0.004)
        return "continue", 0
    if choice == "2" or choice.lower().startswith("s"):
        # special: 65% chance success, deals 2-4x atk, else miss small recoil
        if random.random() < 0.65:
            mult = random.choice([2, 2, 3])
            dmg = random.randint(player.atk * mult - 1, player.atk * mult + 1)
            monster.take_damage(dmg)
            slow_print(f"\nSPECIAL SUCCESS! Kamu melempar jurus memukau: {dmg} damage. ✨", 0.004)
        else:
            recoil = random.randint(0, 2)
            player.take_damage(recoil)
            slow_print(f"\nUps! Special gagal dan kamu terpeleset, mendapat {recoil} recoil damage. 😵", 0.004)
        return "continue", 1  # special uses 1-turn "cooldown" bookkeeping in-game if desired
    if choice == "3" or choice.lower().startswith("h"):
        if potions > 0:
            heal_amt = random.randint(4, 7)
            player.hp += heal_amt
            if player.hp > player.max_hp:
                player.hp = player.max_hp
            slow_print(f"\nKamu meminum potion dan pulih {heal_amt} HP. 🧪", 0.004)
            return "continue", -1  # used potion
        else:
            slow_print("\nGak ada potion tersisa! 😭", 0.004)
            return "continue", 0
    if choice == "4" or choice.lower().startswith("r"):
        # 50% success
        if random.random() < 0.5:
            slow_print("\nKamu berhasil kabur dengan gaya! 🏃‍♀️💨", 0.004)
            return "run", 0
        else:
            slow_print("\nGagal kabur — monster dapet free hit! 😖", 0.004)
            return "failed_run", 0

    slow_print("\nInput nggak dikenal — dianggap 'attack'.", 0.004)
    dmg = random.randint(player.atk - 1, player.atk + 2)
    monster.take_damage(dmg)
    slow_print(f"Kamu menyerang dan menghasilkan {dmg} damage.", 0.004)
    return "continue", 0

def monster_turn(player, monster, free_hit=False):
    if not monster.is_alive():
        return
    # monster action: choose between normal attack and quirky move
    if free_hit:
        dmg = monster.atk + random.randint(0, 2)
        player.take_damage(dmg)
        slow_print(f"{monster.name} mendapat kesempatan dan menyerangmu! {dmg} damage. 😵", 0.004)
        return

    move = random.choice(["attack", "flavor"])
    if move == "attack":
        dmg = monster.atk + random.randint(-1, 2)
        if dmg < 0: dmg = 0
        player.take_damage(dmg)
        slow_print(f"{monster.name} menyerang dan memberi {dmg} damage. 🐾", 0.004)
    else:
        # quirky move: either self-heal, buff, or silly debuff
        act = random.choice(["heal", "taunt", "zap"])
        if act == "heal":
            heal = random.randint(1, 3)
            monster.hp += heal
            if monster.hp > monster.max_hp:
                monster.hp = monster.max_hp
            slow_print(f"{monster.name} minum teh hangat dan pulih {heal} HP. ☕", 0.004)
        elif act == "taunt":
            slow_print(f"{monster.name} melakukan taunt aneh — kamu terganggu tapi gak terluka. 😒", 0.004)
        else:
            # small zap: reduce player atk next turn? we'll just do small damage
            dmg = 1
            player.take_damage(dmg)
            slow_print(f"{monster.name} nyetrum kamu sedikit — {dmg} damage. ⚡", 0.004)

def intro():
    slow_print("Selamat datang di... Emoji Dungeon! 🏰✨", 0.02)
    slow_print("Kumpulkan keberanian, potion, dan selera humor untuk menghadapi monster-monster lucu.", 0.01)
    print()

def play_game():
    name = input("Nama pahlawanmu: ").strip() or "Adventurer"
    player = create_player(name)
    potions = 2
    turn = 1
    score = 0
    high = load_highscore()
    slow_print(f"\nHighscore saat ini: {high.get('score',0)} oleh {high.get('name')}\n", 0.003)

    intro()

    while player.is_alive():
        slow_print(f"\n=== Ruangan #{turn} ===", 0.006)
        monster = create_random_monster(turn)
        slow_print(f"Muncul: {monster.emoji}  {monster.name} ( {monster.flavor} )", 0.003)

        # fight loop
        while monster.is_alive() and player.is_alive():
            print_status(player, monster)
            state, potion_change = player_turn(player, monster, potions, turn)
            if potion_change == -1:
                potions -= 1
            if state == "run":
                # successful run -> skip to next room (no score)
                break
            if state == "failed_run":
                monster_turn(player, monster, free_hit=True)
                if not player.is_alive():
                    break
                continue

            # if monster died from player's action:
            if not monster.is_alive():
                slow_print(f"\n{monster.name} tumbang! Kamu menang di ruangan ini. 🎉", 0.004)
                gained = 1 + random.randint(0, turn // 2)
                score += gained
                slow_print(f"Kamu mendapatkan {gained} poin. Total score: {score}", 0.003)
                # small chance to find a potion
                if random.random() < 0.25:
                    potions += 1
                    slow_print("Kamu menemukan 1 potion! 🧪", 0.003)
                break

            # monster's turn
            monster_turn(player, monster)
            if not player.is_alive():
                slow_print("\nKamu jatuh pingsan... Game over. 💀", 0.003)
                break

        # after room resolution
        if not player.is_alive():
            break

        # Option to continue or quit with score
        print("\nMau lanjut ke ruangan berikutnya? (y/n)")
        cont = input("> ").strip().lower()
        if cont and cont[0] == "n":
            slow_print(f"\nKamu memilih mundur dengan anggun. Total score: {score} 🎖️", 0.003)
            break

        turn += 1
        # small heal between rooms
        rest = random.randint(0, 2)
        if rest > 0:
            player.hp += rest
            if player.hp > player.max_hp:
                player.hp = player.max_hp
            slow_print(f"Kamu istirahat sebentar dan pulih {rest} HP. 💤", 0.003)

    # End: show score and maybe highscore
    slow_print(f"\n=== Permainan Berakhir ===\nSkor akhir: {score}", 0.006)
    high = load_highscore()
    if score > high.get("score", 0):
        slow_print("Wah! Kamu memecahkan highscore! 🏆", 0.006)
        save_highscore(player.name, score)
    else:
        slow_print(f"Highscore tetap: {high.get('score')} oleh {high.get('name')}", 0.006)

    slow_print("Terima kasih sudah bermain Emoji Dungeon! Sampai jumpa. 👋", 0.006)

# ---------- Main ----------
if __name__ == "__main__":
    try:
        play_game()
    except KeyboardInterrupt:
        print("\nBye! (dibatalkan).")
