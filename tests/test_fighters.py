import pytest
import sys
import os

# Добавляем путь для импорта модулей проекта
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from fighters.core import Boxer, Karate, Judoka, Fight


class TestFighters:
    """Тесты для базового класса Fighter и наследующих его"""
    
    def test_boxer_initialization(self):
        """Тест инициализации боксера"""
        # Arrange, act
        boxer = Boxer("Боксер1")
        
        # Assert
        assert boxer.get_name() == "Боксер1"
        assert boxer.get_health() == 80
        assert boxer.get_damage() == 30
    
    def test_karate_attack_reduces_opponent_health(self):
        """Тест на уменьшение здоровья при атаке"""
        # Arrange
        karate = Karate("Каратист1")
        boxer = Boxer("Боксер1")
        initial_health = boxer.get_health()
        
        # Act
        karate.attack(boxer)
        
        # Assert
        assert boxer.get_health() == initial_health - karate.get_damage()
    
    def test_total_damage_calculation_after_multiple_attacks(self):
        """Тест подсчета общего урона после нескольких атак"""
        # Arrange
        judoka = Judoka("Дзюдоист1")
        karate = Karate("Каратист1")
        
        # Act
        judoka.attack(karate)
        judoka.attack(karate)
        
        # Assert
        assert judoka.get_total_damage() == 32
    
    def test_fighters_equality_with_same_stats(self):
        """Тест сравнения бойцов с одинаковыми характеристиками"""
        # Arrange
        boxer1 = Boxer("Боксер1")
        boxer2 = Boxer("Боксер2")
        karate = Karate("Каратист")
        
        # Assert
        assert boxer1 == boxer2
        assert not (boxer1 == karate) 
    
    def test_attack_on_defeated_opponent(self):
        """Тест атаки на побежденного противника"""
        # Arrange
        boxer = Boxer("Боксер1")
        karate = Karate("Каратист1")
        
        # Act
        for i in range (0, 4):
            boxer.attack(karate)
        
        # Assert
        assert karate.get_health() <= 0


class TestFight:
    """Тесты для класса Fight"""
    
    def test_fight_initialization(self):
        """Тест корректной инициализации боя"""
        # Arrange
        boxer = Boxer("Боксер1")
        karate = Karate("Каратист1")
        
        # Act
        fight = Fight(boxer, karate)
        
        # Assert
        assert fight.first_character == boxer
        assert fight.second_character == karate