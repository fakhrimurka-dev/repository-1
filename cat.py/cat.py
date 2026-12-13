class Cat:
    def __init__(self, name, age, color):
        self.name = name
        self.age = age
        self.color = color
        self.hunger = 50      # 0 - сыт, 100 - очень голоден
        self.energy = 50      # 0 - устал, 100 - полон сил
        self.mood = 50        # 0 - грустный, 100 - счастливый
        self.is_sleeping = False

    def info(self):
        print(f"Котик {self.name}, {self.age} года, цвет: {self.color}")
        print(f"Голод: {self.hunger}, Энергия: {self.energy}, Настроение: {self.mood}")

    def eat(self, food="корм"):
        if self.is_sleeping:
            print(f"{self.name} спит и не может есть!")
            return
        print(f"{self.name} кушает {food}... Ням-ням!")
        self.hunger = max(0, self.hunger - 30)
        self.energy = min(100, self.energy + 10)
        self.mood = min(100, self.mood + 10)

    def sleep(self):
        print(f"{self.name} лёг спать... Муррр...")
        self.is_sleeping = True
        self.energy = 100
        self.hunger = min(100, self.hunger + 10)

    def wake_up(self):
        print(f"{self.name} проснулся! Потягивается...")
        self.is_sleeping = False

    def play(self):
        if self.is_sleeping:
            print(f"{self.name} спит! Не буди его!")
            return
        if self.energy < 20:
            print(f"{self.name} слишком устал для игр, ему нужно поспать.")
            return
        print(f"{self.name} играет с клубочком! Так весело!")
        self.energy = max(0, self.energy - 25)
        self.hunger = min(100, self.hunger + 20)
        self.mood = min(100, self.mood + 20)

    def meow(self):
        if self.is_sleeping:
            print("...тихое мурчание во сне...")
        elif self.hunger > 70:
            print(f"{self.name}: МЯЯЯУ! Я голоден! Покорми меня!")
        elif self.mood > 70:
            print(f"{self.name}: Муррр... Я счастлив!")
        else:
            print(f"{self.name}: Мяу!")

    def birthday(self):
        self.age += 1
        print(f"У {self.name} день рождения! Ему уже {self.age}!")

# --- Жизнь котика ---
my_cat = Cat(name="Мурзик", age=2, color="рыжий")

my_cat.info()
print("---")
my_cat.meow()
my_cat.play()
my_cat.eat("рыбку")
my_cat.meow()
my_cat.sleep()
my_cat.meow()
my_cat.wake_up()
my_cat.play()
my_cat.birthday()
print("---")
my_cat.info()
