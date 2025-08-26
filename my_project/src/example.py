import os
import json
#import requests
import httpx
import pandas as pd


class VKStatistics:
    def __init__(self, token_user, version, domain):
        self.token_user = token_user
        self.version = version
        self.domain = domain
        self.data = []

    @classmethod
    def fetch_posts(cls, count=10):
        """Fetch posts from the VK wall."""
        response = requests.get('https://api.vk.com/method/wall.get',
                                params={
                                    'access_token': cls.token_user,
                                    'v': cls.version,
                                    'domain': cls.domain,
                                    'count': count,
                                    'filter': 'owner'
                                })
        response_data = response.json()
        cls.data = response_data.get('response', {}).get('items', [])

    def count_photos(self):
        """Count the number of photos in each post."""
        id_list = []
        photo_count_list = []

        for post in self.data:
            id_list.append(post['id'])
            attachments = post.get('attachments', [])
            photo_count_list.append(len(attachments))

        return pd.DataFrame({'id': id_list, 'photo.count': photo_count_list})

    def save_to_csv(self, df, filename='df_photo.csv'):
        """Save DataFrame to a CSV file."""
        df.to_csv(filename, index=False)


# Пример использования класса
if __name__ == "__main__":
    TOKEN_USER = "vk1.a.GVRakqC7sP1qtP_rnnPhKuKFXjVqNiwtQAlwzO2soyx8RdZe6pvUMfCeVSKg8lIsTCxuTcnjm5zUd9PxEC8qSYRMj7RTpiFbIN32zESeLn4bAUPIrr_yzV3W6sKhqVlQ6NSQXjKeNLjpUE7afRo8OiEco0QGXKdO3t-F0qIWSvb2GNtawJTpP0H6Qna8VmkW1yklI6emeH23wCexDJJ0_Q"
    VERSION = "5.199"
    DOMAIN = "nrmusicru"

    vk_stats = VKStatistics(TOKEN_USER, VERSION, DOMAIN)
    vk_stats.fetch_posts(count=10)  # вызов метода для получения постов
    df_photo = vk_stats.count_photos()  # подсчет фотографий
    vk_stats.save_to_csv(df_photo)  # сохранение в CSV
