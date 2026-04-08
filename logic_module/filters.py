from abc import ABC, abstractmethod
# В целом все это делать не обязательно, просто только недавно делал проект
# с генерацией задач, там похожий подход был с generator's )))
# Решил повторить chain of responsibility, удобно в случае расширения количества фильтров
# но в данной задаче практически бесполезно, скорость обработки фильтров не увеличить так
# Так как в случае: если какой-либо фильтр вернет пустой список исходных героев, то дальнейшие
# фильтры выполнятся мгновенно, мы ничего не сэкономим

class Filter_Base(ABC):

    def __init__(self, next_filter = None):
        self.next: Filter_Base = next_filter

    def apply(self, data: list) -> list:
        """
        Общий метод, необходимый для цепочки ответственностей
        """

        result = self.filter(data=data)
        if self.next is not None:
            return self.next.apply(result)

        return result
    
    def add_filter(self, filter):
        self.next = filter



    @abstractmethod
    def filter(self, data) -> list:
        """
        Собственная логика для каждого фильтра
        """
        raise NotImplementedError
    

class Filter_Gender(Filter_Base):

    def __init__(self, gender: str, next_filter: Filter_Base=None):
        super().__init__(next_filter)
        self.gender = gender

    def filter(self, data: list) -> list:
        result = []
        genders = set()
        for heroes in data:
            if heroes["appearance"]["gender"] == self.gender:
                result.append(heroes)
        return result


class Filter_Has_Work(Filter_Base):

    def __init__(self, has_work: bool, next_filter: Filter_Base=None):
        super().__init__(next_filter)
        self.has_work = has_work

    # Выводил список всех существующих работ, если убрать работы с "-", то получим всего 230 реальных работ
    # По ути там даже нет None в списке, но проверку оставлю на всякий случай
    def filter(self, data: list) -> list:
        result = []
        if self.has_work:
            for heroes in data:
                work = heroes["work"]["occupation"]
                if work is not None and work != "-" and work != "":
                    result.append(heroes)

        # Такое ощущение, что можно сделать без дополнительного условия по self.has_work
        # Просто выполнять инверсию условия отбора
        # Типо если self.has_work, то условие выше мы просто инвертируем, но не вижу смысла усложнять читаемость

        else:
            for heroes in data:
                work = heroes["work"]["occupation"]
                if work is None or work == "-" or work == "":
                    result.append(heroes)

        return result