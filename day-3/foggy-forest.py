import os
from dotenv import load_dotenv
import requests

load_dotenv()

url = "https://adventofcode.com/2026/day/3/input"
response = requests.get(
    url=url,
    cookies={"session": os.getenv("SESSION_COOKIE_VALUE")}
)

forest = list(response.text.strip())
formatted_forest = []

each_row = []
for i in range(len(forest)):
    if forest[i] == '\n':
        formatted_forest.append(each_row)
        each_row = []
    else:
        each_row.append(forest[i])

print(len(formatted_forest))



