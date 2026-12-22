import os
from datetime import datetime
import pandas as pd
import vk_api
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("VK_SERVICE_TOKEN")

vk_session = vk_api.VkApi(token=token)
vk = vk_session.get_api()

artist_domain = "oxxxymiron"
response = vk.wall.get(domain=artist_domain, count=50)

songs = []

for post in response['items']:
    post_date = datetime.fromtimestamp(post['date']).strftime('%Y-%m-%d')
    likes = post.get('likes', {}).get('count', 0)
    reposts = post.get('reposts', {}).get('count', 0)
    views = post.get('views', {}).get('count', 0)

    for att in post.get("attachments", []):
        if att["type"] == "audio":
            audio = att["audio"]
            songs.append({
                "artist": audio.get("artist"),
                "title": audio.get("title"),
                "duration_sec": audio.get("duration"),
                "release_post_date": post_date,
                "post_likes": likes,
                "post_reposts": reposts,
                "post_views": views,
            })
            if len(songs) >= 10:
                break
    if len(songs) >= 10:
        break

df = pd.DataFrame(songs)
df.to_csv('data/vk_songs.csv', index=False, encoding='utf-8-sig')
print(f'Collected {len(df)} songs:')
print(df)