movement = ()

class hero:
  def __init__(self, health, damage, position, inventory):
    self.health = health
    self.damage = damage 
    self.position = position
    self.inventory = inventory

  def attack(self):
    pass

  def pickup(self):
    pass

class enemy:
  def __init__(self, health, damage, position):
    self.health = health
    self.damage = damage
    self.position = position

  def patr(self):
    pass

  def attack(self):
    pass

class item:
  def __init__(self, name, type, position):
    self.name = name
    self.type = type
    self.position = position

  def pickup(self):
    pass

class dungeon:
  def __init__(self, name, position):
    self.name = name
    self.position = position

  def enter(self):
    pass


class position:
  def __init__(self, x, y):
    self.x = x
    self.y = y

  def move(self, x, y):
    self.x = self.x + x
    self.y = self.y + y
    
  def exit(self):
    pass