class Hero:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.gold = 0
        self.position = 0

    def move_right(self):
        self.position += 1
        print(f"{self.name} moves to position {self.position} (right)")

    def move_left(self):
        self.position -= 1
        print(f"{self.name} moves to position {self.position} (left)")

    def attack(self, enemy):
        if self.position == enemy.position:
            enemy.health -= 50
            print(f"{self.name} attacks {enemy.name}! {enemy.name}'s health: {enemy.health}")
            if enemy.health <= 0:
                print(f"{enemy.name} is defeated!")
        else:
            print(f"{enemy.name} is too far to attack.")

    def collect_coin(self, coin):
        if self.position == coin.position:
            self.gold += coin.value
            print(f"{self.name} collects a coin worth {coin.value}. Total gold: {self.gold}")
        else:
            print("No coin to collect here.")

class Enemy:
    def __init__(self, name, position):
        self.name = name
        self.health = 100
        self.position = position

class Coin:
    def __init__(self, value, position):
        self.value = value
        self.position = position

# Simulasi permainan
hero = Hero("Knight")
enemy = Enemy("Ogre", 3)
coin = Coin(10, 2)

# Gerakan & aksi mirip CodeCombat level awal
hero.move_right()     # posisi 1
hero.move_right()     # posisi 2
hero.collect_coin(coin)

hero.move_right()     # posisi 3
hero.attack(enemy)

hero.attack(enemy)    # menyerang lagi jika belum mati