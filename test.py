class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_info(self):
        return f"{self.__first_name} {self.__last_name}"

    def get_salary(self):
        return self.__salary

