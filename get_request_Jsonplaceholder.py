import requests

responce = requests.get('https://jsonplaceholder.typicode.com/posts')

posts = responce.json()

for i, posts in enumerate(posts[:5]):
    print(f'Пост: {i + 1}')
    print(f'Заголовок: {posts['title']}')
    print(f'Тело поста: {posts['body']}')
    print("-" * 80)