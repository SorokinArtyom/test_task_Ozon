import requests
from filters import Filter_Gender, Filter_Has_Work

def filter_function(gender: str, has_work: bool):

    response = requests.get(url="https://cdn.jsdelivr.net/gh/akabab/superhero-api@0.3.0/api/all.json")
    data: list = response.json()

    chain = Filter_Gender(gender=gender, next_filter=Filter_Has_Work(has_work=has_work))
    result = chain.apply(data)

    return result


# FOR EXAMPLE:
# data = filter_function("Male", True)
# print (data)
# print (len(data))