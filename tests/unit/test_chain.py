import json
import requests
from logic_module.filters import Filter_Gender, Filter_Has_Work

# Тест любой конфигурации фильров, можно настроить любой
def test_chain():

    with open('data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    chain = Filter_Gender(gender="Female", next_filter=Filter_Has_Work(has_work=True))
    result = chain.apply(data)
    for hero in result:
        assert hero["appearance"]["gender"] == "Female"
        assert hero["work"]["occupation"] not in ["", "-", None]
    # 140 + 256 + 50 + 102 = 548, а всего записей 563... Где-то еще 15 не найденных фильтрами...

# Тест, когда записей подходящих не найдено, ни одной
def test_zero_matches():
    with open('data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    data = data[:50]
    # герои с не указанным полом находятся только по id = 88, 135, 235, 254, 258 и т.д. там 15 штук
    chain = Filter_Gender(gender="-", next_filter=Filter_Has_Work(has_work=True))
    result = chain.apply(data)
    assert len(result) == 0

def test_all_chains():
    with open('data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    # chains = {
    #     1: Filter_Gender(gender="-", next_filter=Filter_Has_Work(has_work=True)),
    #     2: Filter_Gender(gender="-", next_filter=Filter_Has_Work(has_work=False)),
    #     3: Filter_Gender(gender="Male", next_filter=Filter_Has_Work(has_work=True)),
    #     4: Filter_Gender(gender="Male", next_filter=Filter_Has_Work(has_work=False)),
    #     5: Filter_Gender(gender="Female", next_filter=Filter_Has_Work(has_work=True)),
    #     6: Filter_Gender(gender="Female", next_filter=Filter_Has_Work(has_work=False))
    # }

    genders = ["Male", "Female", "-"]
    work_options = [True, False]

    expected_counts = {
        ("-", True): 8,
        ("-", False): 7,
        ("Male", True): 256,
        ("Male", False): 140,
        ("Female", True): 102,
        ("Female", False): 50,
    }
    for gender in genders:
        for has_work in work_options:
            chain = Filter_Gender(
                gender=gender,
                next_filter=Filter_Has_Work(has_work=has_work)
            )

            result = chain.apply(data)
            for heroes in result:
                assert heroes["appearance"]["gender"] == gender
                work = heroes["work"]["occupation"]
                if has_work:
                    assert work is not None and work != "-" and work != ""
                else:
                    assert work is None or work == "-" or work == ""
            # Неудобная конструкция, хотел сначала просто через нумерацию, но решил попробовать, получится ли без нее
            assert len(result) == expected_counts[(gender, has_work)]


# Предыдущие тесты проводили работу с данными из предзагруженного файла, хотя требования то были к тестированию API
# Так что, выполним тест, аналогичный первому, но получая данные из запроса
def test_API():
    response = requests.get(url="https://cdn.jsdelivr.net/gh/akabab/superhero-api@0.3.0/api/all.json")
    data: list = response.json()

    chain = Filter_Gender(gender="Male", next_filter=Filter_Has_Work(has_work=True))
    result = chain.apply(data)
    for hero in result:
        assert hero["appearance"]["gender"] == "Male"
        assert hero["work"]["occupation"] not in ["", "-", None]

# Ну вроде все...