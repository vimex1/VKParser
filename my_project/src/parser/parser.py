import vk_api
import csv
import time
from tqdm import tqdm

# Токен доступа (замени на свой)
token = "vk1.a.tcvJzAtS0OlQaosTsZkp-FWbHX6hGsJROmsCLwSx4XMSepkVrGT4_Pbyyou-hgHJBrVqtVaNB0gxe2dfgct2o8Z8AcS28G90GNSDbvMBNtYFR-llSGyIq5qeLOCqbZeswGrsGhGFlhvVSbPrrhmVn-BX1T-1BsZVfMLHO5SCY2ZzZcvvI6mIxi-eW6lSP1gXcRvrOX_391tjDLpW6iAcbw"
# ID группы (Можно просто название в ссылке)
group_id = [#"vk", "mudakoff", "toporcc", "ogbuda", "etorostovnadonu"]
            "morgenshtern"] #"ovsyanochan", "vk365", "dayvinchik", "kino_kaif", "ifun"]
            #"fuck_humor", "borsch", "ilikes", "vkmusic", "iwantyou",
            #"nrmusicru", "men", "public107497838", "exclusive_muzic", "smeyaka"]


vk_session = vk_api.VkApi(token=token)
vk = vk_session.get_api()


def get_group_members(group_id):
    members = []
    offset = 0
    count = 1000  # Максимум 1000 пользователей за раз
    total_count = vk.groups.getMembers(group_id=group_id)["count"]

    print(f"Общее количество подписчиков: {total_count}")

    while True:
        response = vk.groups.getMembers(
            group_id=group_id, offset=offset, count=count, fields="bdate"
        )
        members.extend(response["items"])

        print(f"Загружено {len(members)} из {total_count} подписчиков...")
        #time.sleep(0.1)  # Чуть чуть замедлим запросы

        offset += count
        if offset >= total_count:
            break

    return members


# Фильтрация по возрасту
def filter_by_age(members, min_age=14, max_age=22):
    filtered_members = []
    print(f"Фильтрация подписчиков по возрасту {min_age}-{max_age}...")

    for member in tqdm(members, desc="Фильтрация"):
        if "bdate" in member and len(member["bdate"].split(".")) == 3:
            day, month, year = map(int, member["bdate"].split("."))
            age = 2024 - year
            if min_age <= age <= max_age:
                filtered_members.append(f"https://vk.com/id{member['id']}")

    return filtered_members


def save_to_csv(profile_links, filename):
    with open(filename, 'w', newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Profile Link"])
        for link in profile_links:
            writer.writerow([link])

for id in group_id:
    print(f"Начат парсинг сообщества {id}")
    file_name = "vk_members_" + id + ".csv"

    members = get_group_members(id)
    filtered_members = filter_by_age(members)
    save_to_csv(filtered_members, file_name)

    print(f"Собрано {len(filtered_members)} профилей в возрастном диапазоне 14-22.\n")