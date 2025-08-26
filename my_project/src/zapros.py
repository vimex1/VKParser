import httpx
import json
import os
import csv
import vk_api
from datetime import datetime

TOKEN_USER = "vk1.a.Gvfmr9v90WrZdE9hL5roJdK8yO_CYAgVsq4ntgRN2HCt-ITYhbpAh2btnA9AaLHyQ9vpJ06uGV1mTz7D22LrWmIllE3rwauOfcfoWyAPkCUMfBuimfzD_revK5HqqZ1ivZaU3bAEKw-Yqqoz0kybhnTzt2JtuJhpHJ5WSxYfuVRfPAWFobIXRhWuv_5RMkqf86P9LcDwMunRmQplpN8AgQ"

VERSION = "5.199"
# Инициализация сессии
vk_session = vk_api.VkApi(token=TOKEN_USER)
vk = vk_session.get_api()

# id вашей группы или её короткое имя
group_id = 'shawtytepl'  # Например, 'club123456789' или 'your_group_name'

# Получаем список подписчиков группы
while True:
    offset += count
def get_group_followers(group_id, count=1000, offset=0):
    followers = vk.groups.getMembers(group_id=group_id, count=count, offset=offset)
    return followers['items']

# Получаем информацию о пользователе
def get_user_info(user_ids):
    user_info = vk.users.get(user_ids=user_ids, fields='bdate')
    return user_info

# Проверка возраста
def age_check(bdate):
    if bdate:
        try:
            birth_date = datetime.strptime(bdate, '%d.%m.%Y')
            age = (datetime.now() - birth_date).days // 365
            return 14 <= age <= 20
        except ValueError:
            return False
    return False

# Пример получения подписчиков
followers = get_group_followers(group_id)
print(followers)

# Список id подходящих подписчиков
valid_followers = []

# Получаем информацию о всех подписчиках и проверяем возраст
for follower_id in followers:
    user_info = get_user_info(follower_id)
    if user_info:
        bdate = user_info[0].get('bdate', None)
        if age_check(bdate):
            valid_followers.append(follower_id)

print("Подписчики с возрастом от 14 до 20 лет:", len(valid_followers))
