# Задача 47. Умный дом

from abc import ABC, abstractmethod

# Родительский класс
class Device(ABC):
    def __init__(self, name):
        self.name = name
        self.__is_on = False

    def turn_on(self):
        self.__is_on = True

    def turn_off(self):
        self.__is_on = False

    def get_status(self):
        return self.__is_on 

    @abstractmethod
    def energy(self, hours):
        pass

# Класс лампы
class Lamp(Device):
    def __init__(self):
        super().__init__("Лампа")
        self.power = 10

    def energy(self, hours):
        if self.get_status():
            return self.power * hours / 1000
        return 0

# Класс обогревателя
class Heater(Device):
    def __init__(self):
        super().__init__("Обогреватель")
        self.power = 2000
        self.economy_power = 1200
        self.temperature = 20

    def set_economy(self, mode):
        if mode:
            self.power = self.economy_power
        else:
            self.power = 2000

    def set_temperature(self, temperature):
        self.temperature = temperature

    def energy(self, hours):
        if self.get_status():
            return self.power * hours / 1000
        return 0

# Класс холодильника
class Frige(Device):
    def __init__(self):
        super().__init__("холодильник")
        self.power = 150

    def energy(self, hours):
        if self.get_status():
            return self.power * hours / 3 / 1000
        return 0

# Список приборов 
devices = [Lamp(), Heater(), Frige()]

# Получаем обогреватель из списка 
heater = devices[1]

# Главное меню
while True:
    print("\n-----УМНЫЙ ДОМ-----")
    print("1. Показать приборы")
    print("2. Включить прибор")
    print("3. Выключить прибор")
    print("4. Расход электричества")
    print("5. Изменить температуру")
    print("6. Режим Никого дома")
    print("7. Режим Охрана")
    print("0. Выход")

    choice = input("Выберите пункт: ")

    # Показать приборы
    if choice == "1":
        for device in devices:
            if device.get_status():
                status = "Включён"
            else:
                status = "Выключен"
            print(device.name, "-", status)

    # Включить прибор 
    elif choice == "2":
        print("0. Лампа")
        print("1. Обогреватель")
        print("2. Холодильник")

        number = int(input("Выберите прибор: "))

        devices[number].turn_on()
        print("Прибор включён")

    # Выключить прибор
    elif choice == "3":
        print("0. Лампа")
        print("1. Обогреватель")
        print("2. Холодильник")

        number = int(input("Выберите прибор: "))

        devices[number].turn_off()
        print("Прибор выключен")

    # Расход электричества
    elif choice == "4":
        hours = float(input("Введите количество часов: "))
        total = 0

        for device in devices:
            total += device.energy(hours)

        print("Общий расход:", total, "кВт * ч")

    # Изменить температуру
    elif choice == "5":
        temperature =int(input("Введите температуру: "))
        heater.set_temperature(temperature)
        print("Температура изменена")

    # Режим Никого дома
    elif choice == "6":
        for device in devices:
            device.turn_off()
        print("Все приборы выключены")

    # Режим Охрана
    elif choice == "7":
        for device in devices:
            if device.get_status():
                print(device.name, "включен")

        print("Проверка завершена")

    # Выход
    elif choice == "0":
        print("Выход из программы")
        break
    else:
        print("Неверный пункт меню")

