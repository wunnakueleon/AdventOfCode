from dotenv import load_dotenv
import requests
import os

load_dotenv()

url = "https://adventofcode.com/2026/day/2/input"
response = requests.get(
    url=url,
    cookies={"session": os.getenv("SESSION_COOKIE_VALUE")}
)

WAYPOINT = list("roygbv")

program_instructions = list(response.text.strip())






