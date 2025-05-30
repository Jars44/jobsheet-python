import time

class Hero:
    def __init__(self, name, health, coin, position):
        self.name = name
        self.health = health
        self.coin = coin
        self.position = position  # [x, y]

    def move_right(self):
        self.position[0] += 1
        print(f"{self.name} berpindah ke kanan ke posisi {self.position}")

    def move_left(self):
        self.position[0] -= 1
        print(f"{self.name} berpindah ke kiri ke posisi {self.position}")

    def move_up(self):
        self.position[1] += 1
        print(f"{self.name} berpindah ke atas ke posisi {self.position}")

    def move_down(self):
        self.position[1] -= 1
        print(f"{self.name} berpindah ke bawah ke posisi {self.position}")

    def attack(self, enemy):
        if self.position == enemy.position:
            enemy.health -= 50
            print(f"{self.name} menyerang {enemy.name}! Nyawa {enemy.name}: {enemy.health}")
            if enemy.health <= 0:
                print(f"{enemy.name} telah dikalahkan!")
                return True
        else:
            print(f"{enemy.name} terlalu jauh untuk diserang.")
        return False

    def collect_coin(self, coin):
        if self.position == coin.position:
            self.coin += coin.value
            print(f"{self.name} mengambil koin bernilai {coin.value}. Total koin: {self.coin}")
        else:
            print("Tidak ada koin di posisi ini.")

    def under_attack(self, damage):
        self.health -= damage
        print(f"{self.name} diserang! Nyawa sekarang: {self.health}")
        if self.health <= 0:
            print(f"{self.name} telah gugur!")

class Enemy:
    def __init__(self, name, health, position):
        self.name = name
        self.health = health
        self.position = position

    def attack_hero(self, hero):
        if self.health > 0 and self.position == hero.position:
            hero.under_attack(20)

class Coin:
    def __init__(self, value, position):
        self.value = value
        self.position = position  

# Inisialisasi permainan
hero = Hero("Anya", 100, 0, [0, 0])
enemy = Enemy("Treg", 100, [2, 1])
coin = Coin(10, [1, 0])

# Gerakan karakter
hero.move_right()    # [1, 0]
time.sleep(1)

hero.collect_coin(coin)
time.sleep(1)

hero.move_up()     # [1, 1]
time.sleep(1)

hero.move_right()    # [2, 1]
print("Anya ragu untuk menyerang...")
time.sleep(2)

enemy.attack_hero(hero)
time.sleep(1)

# Hero menyerang musuh
hero.attack(enemy)
time.sleep(1)

# Jika musuh masih hidup, musuh menyerang balik
if enemy.health > 0:
    print("Musuh masih hidup dan menyerang balik!")
    time.sleep(1)
    enemy.attack_hero(hero)
    time.sleep(1)

# Hero menyerang lagi
hero.attack(enemy)