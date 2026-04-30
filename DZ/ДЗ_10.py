class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def make_sound(self):
        print(f"Животное издает звук")

    def eat(self):
        return f'{self.name} ест'
    
    def get_info(self):
        return(f'Имя - {self.name}, возраст - {self.age}')
    

class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def make_sound(self):
        print('Гав-гав!')
    
    def get_info(self):
        return(f'Собака: {self.name}, возраст - {self.age}, порода: {self.breed}')


class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color

    def make_sound(self):
        print('Мяу!')
    
    def get_info(self):
        return(f'Кошка: {self.name}, возраст - {self.age}, цвет: {self.color}')


class Parrot(Animal):
    def __init__(self, name, age, can_talk=False):
        super().__init__(name, age)
        self.can_talk = can_talk

    def make_sound(self):
        print('Чик-чирик!')
    
    def get_info(self):
        return(f'Попугай: {self.name}, возраст - {self.age}, умеет говорить: {self.can_talk}')


class Zoo:
    def __init__(self):
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)

    def show_animals(self):
        if not self.animals:
            print("\nВ зоопарке нет животных")
            return
        for animal in self.animals:
            print(f'\n{animal.get_info()}')

    def make_all_sounds(self):
        if not self.animals:
            print("\nВ зоопарке нет животных")
            return
        for animal in self.animals:
            print(f"\n{animal.name}: ", end="")
            animal.make_sound()

    def feed_all(self):
        if not self.animals:
            print("В зоопарке нет животных")
            return
        for animal in self.animals:
            animal.eat()

    def find_animal(self, name):
        for animal in self.animals:
            if animal.name == name:
                return animal
        return None


my_zoo = Zoo()

dog1 = Dog("Рекс", 5, "Овчарка")
dog2 = Dog("Шарик", 7, "Дворняга")
cat1 = Cat("Персик", 2, "Рыжий")
cat2 = Cat("Мавр", 4, "Черный")
parrot1 = Parrot("Кеша", 1, True)
parrot2 = Parrot("Гоша", 2, False)
print(dog1.eat())

my_zoo.add_animal(dog1)
my_zoo.add_animal(dog2)
my_zoo.add_animal(cat1)
my_zoo.add_animal(cat2)
my_zoo.add_animal(parrot1)
my_zoo.add_animal(parrot2)

my_zoo.show_animals()
my_zoo.make_all_sounds()
my_zoo.feed_all()

search_name = input('\nВведите кличку животного: ').strip().capitalize()
found_animal = my_zoo.find_animal(search_name)

if found_animal:
    print(f'\n{found_animal.get_info()}')
else:
    print(f'\nЖивотное {search_name} не найдено в зоопарке')