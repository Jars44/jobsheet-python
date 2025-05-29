class Hero:
  def __init__(self, health, damage, position):
    self.health = health
    self.damage = damage
    self.position = position

class Enemy:
  def __init__(self, health, damage, position):
    self.health = health
    self.damage = damage
    self.position = position
    
class Items:
  def __init__(self, position):
    self.position = position