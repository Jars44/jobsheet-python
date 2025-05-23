movement = ()

class hero:
  def __init__(self, health, damage, position, inventory):
    self.health = health
    self.damage = damage 
    self.position = position
    self.inventory = inventory

  def move(self, right, left, up, down):
    if right == True:
      self.position = self.position = x + 5
    elif left == True:
      self.position = self.position - 5
    elif up == True:
      self.position = self.position + 5
    elif down == True:
      self.position = self.position - 5
      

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