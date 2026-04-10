import logging
import random


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename="sims_life.log",
    filemode="w",
    encoding="utf-8"
)


def error_logger(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            logging.error(f"Помилка у функції {func.__name__}: {e}")
            print(f"Помилка оброблена: {e}")
            return None

    return wrapper


class Human:
    def __init__(self, name="Sim"):
        self.name = name
        self.money = 100
        self.gladness = 50
        logging.info(f"Створено персонажа {self.name}")

    @error_logger
    def work(self):
        if self.money < 0:
            raise ValueError("Гроші не можуть бути від'ємними!")

        gain = random.randint(10, 50)
        self.money += gain
        self.gladness -= 5
        logging.info(f"{self.name} попрацював. Заробив: {gain}, Радість: {self.gladness}")

    @error_logger
    def chill(self):
        self.gladness += 10
        self.money -= 5
        logging.info(f"{self.name} відпочив. Радість: {self.gladness}, Гроші: {self.money}")


# --- ТЕСТ СИМУЛЯЦІЇ ---
nick = Human(name="Nick")
nick.work()
nick.chill()

print("--- Спроба роботи з від'ємним балансом ---")
nick.money = -50
nick.work()
print("--- Програма продовжує роботу далі ---")
nick.money = 100
nick.work()
print("Симуляція завершена успішно!")