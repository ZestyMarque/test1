import random 
from abc import ABC, abstractmethod 
 
 
class Mixin: 
    def __init__(self, total_damage=0): 
        self.total_damage = total_damage 
 
    def calculate(self, damage): 
        self.total_damage += damage 
 
    def get_total_damage(self): 
        return self.total_damage 
 
 
class Fighter(ABC): 
    def __init__(self, name, health=100, damage=20): 
        self.name = name 
        self.health = health 
        self.damage = damage 
     
    @abstractmethod 
    def attack(self): 
        pass 
 
    def get_name(self): 
        return self.name 
 
    def set_name(self, value): 
        self.name = value 
 
    def get_damage(self): 
        return self.damage 
 
    def set_damage(self, value): 
        self.damage = value 
 
    def get_health(self): 
        return self.health 
 
    def set_health(self, value): 
        self.health = value 
 
    def __str__(self): 
        return f"Имя: {self.name}, Здоровье: {self.health}, Урон: {self.damage}" 
 
    def __eq__(self, other): 
        return self.damage == other.damage and self.health == other.health 
     
    def dec(self, attacker): 
        print(attacker + ' атакует') 
 
 
class Boxer(Fighter, Mixin): 
    def __init__(self, name): 
        super().__init__(name) 
        self.name = name 
        self.health = 80 
        self.damage = 30 
        self.total_damage = 0 
 
    def attack(self, opponent): 
        opponent.health -= self.damage 
        self.calculate(self.damage) 
        self.dec(self.name) 
        print(f"{self.name} нанес сильный удар: {self.damage} урона. Здоровье противника ({opponent.name}): {opponent.health}") 
 
class Karate(Fighter, Mixin): 
    def __init__(self, name): 
        super().__init__(name) 
        self.name = name 
        self.health = 100 
        self.damage = 20 
        self.total_damage = 0 
 
    def attack(self, opponent): 
        opponent.health -= self.damage 
        self.calculate(self.damage) 
        self.dec(self.name) 
        print(f"{self.name} нанес удар ногой: {self.damage} урона. Здоровье противника ({opponent.name}): {opponent.health}") 
 
class Judoka(Fighter, Mixin): 
    def __init__(self, name): 
        super().__init__(name) 
        self.name = name 
        self.health = 140 
        self.damage = 16 
        self.total_damage = 0 
 
    def attack(self, opponent): 
        opponent.health -= self.damage 
        self.calculate(self.damage) 
        self.dec(self.name) 
        print(f"{self.name} нанес {self.damage} урона. Здоровье противника ({opponent.name}): {opponent.health}") 


class Fight:
    def __init__(self, first_character, second_character):
        self.first_character = first_character
        self.second_character = second_character

    def fighting(self):
        counter = 0
        while self.first_character.get_health() > 0 and self.second_character.get_health() > 0:
            counter += 1
            attacker = random.choice([self.first_character, self.second_character])
            if attacker == self.first_character:
                opponent = self.second_character
            else:
                opponent = self.first_character
            attacker.attack(opponent)
            if opponent.get_health() <= 0:
                print(f"{attacker.get_name()} победил!")
                print(f'Всего было совершено {counter} атак')
                print(f'{attacker.get_name()} нанес {attacker.get_total_damage()} урона')
                print(f'{opponent.get_name()} нанес {opponent.get_total_damage()} урона')
                break

        
def choose_character(): 
    print("Доступные персонажи:") 
    print("1. Боксер") 
    print("2. Каратист") 
    print("3. Дзюдоист") 
    choice = input("Выберите персонажа (1-3): ") 
    if choice == '1': 
        return Boxer("Боксер") 
    elif choice == '2': 
        return Karate("Каратист") 
    elif choice == '3': 
        return Judoka("Дзюдоист") 
    else: 
        print("Некорректный выбор. Попробуйте еще раз.") 
        return choose_character() 
 
 
if __name__ == "__main__":
    
    print("Выберите первого персонажа:")
    first_character = choose_character()
    print("Выберите второго персонажа:")
    second_character = choose_character()

    print(first_character)
    print(second_character)
    if first_character == second_character:
        print('Бойцы одинаковы')

    fightingg = Fight(first_character, second_character)
    fightingg.fighting()