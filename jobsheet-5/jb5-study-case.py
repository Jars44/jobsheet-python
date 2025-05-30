import time

class Hero:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.gold = 0
        self.position = 0

    def move_right(self):
        self.position += 1
        print(f"{self.name} berpindah ke posisi {self.position} (kanan)")

    def move_left(self):
        self.position -= 1
        print(f"{self.name} berpindah ke posisi {self.position} (kiri)")

    def attack(self, enemy):
        if self.position == enemy.position:
            enemy.health -= 50
            print(f"{self.name} serang {enemy.name}! {enemy.name}'s health: {enemy.health}")
            if enemy.health <= 0:
                print(f"{enemy.name} is defeated!")
                return True
        else:
            print(f"{enemy.name} is too far to attack.")
        return False

    def collect_coin(self, coin):
        if self.position == coin.position:
            self.gold += coin.value
            print(f"{self.name} collects a coin worth {coin.value}. Total gold: {self.gold}")
        else:
            print("No coin to collect here.")

    def take_damage(self, damage):
        self.health -= damage
        print(f"{self.name} is attacked! Health now: {self.health}")
        if self.health <= 0:
            print(f"{self.name} has been defeated!")

class Enemy:
    def __init__(self, name, position):
        self.name = name
        self.health = 100
        self.position = position
        self.last_attack_time = 0

    def attack_hero(self, hero):
        if self.health > 0 and self.position == hero.position:
            hero.take_damage(20)

class Coin:
    def __init__(self, value, position):
        self.value = value
        self.position = position

# Simulasi game
hero = Hero("Knight")
enemy = Enemy("Ogre", 3)
coin = Coin(10, 2)

# Gerakan
hero.move_right()     # Posisi 1
time.sleep(1)

hero.move_right()     # Posisi 2
hero.collect_coin(coin)
time.sleep(1)

hero.move_right()     # Posisi 3
time.sleep(1)

# Hero bertemu enemy tapi tidak langsung menyerang
print("Hero ragu untuk menyerang...")
time.sleep(2)
enemy.attack_hero(hero)  # Enemy menyerang karena hero diam
time.sleep(1)

# Hero menyerang akhirnya
hero.attack(enemy)
time.sleep(1)

# Jika enemy masih hidup, enemy balas menyerang
if enemy.health > 0:
    print("Enemy masih hidup dan menyerang balik!")
    time.sleep(1)
    enemy.attack_hero(hero)
    time.sleep(1)

# Hero serang lagi
hero.attack(enemy)