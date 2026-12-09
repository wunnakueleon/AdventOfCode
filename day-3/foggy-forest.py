import os
from dotenv import load_dotenv
import requests

load_dotenv()

url = "https://adventofcode.com/2026/day/3/input"
response = requests.get(
    url=url,
    cookies={"session": os.getenv("SESSION_COOKIE_VALUE")}
)


forest = list(response.text)

formatted_forest = []

each_row = []
for i in range(len(forest)):
    if forest[i] == '\n':
        formatted_forest.append(each_row)
        each_row = []
    else:
        each_row.append(forest[i])

if each_row:
    formatted_forest.append(each_row)

print(f"The forest has {len(formatted_forest)} lanes")
print(f"Each lane has {len(formatted_forest[0])} trees")


def scout_squares(each_lane, each_tree):
    square_counts = 0
    first_tree = formatted_forest[each_lane][each_tree]
    first_tree_xcor = each_lane
    first_tree_ycor = each_tree

    second_tree = None
    second_tree_xcor = each_lane
    second_tree_ycor = None

    for i in range(each_tree + 1, len(formatted_forest[0])):
        if formatted_forest[each_lane][i] == "#":
            second_tree = formatted_forest[each_lane][i]
            second_tree_ycor = i
            a = second_tree_ycor - first_tree_ycor
            b = 0
            for check in range(each_lane + 1, len(formatted_forest)):
                b += 1
                if formatted_forest[check][first_tree_ycor] == "#" and formatted_forest[check][second_tree_ycor] == "#" and a == b:
                    square_counts += 1
                    

    return square_counts
    


total_square_counts = 0
for each_lane in range(len(formatted_forest)):
    for each_tree in range(len(formatted_forest[each_lane])):
        if formatted_forest[each_lane][each_tree] == "#" and each_lane != len(formatted_forest) - 1 and each_tree != len(formatted_forest[each_lane]) - 1:
            total_square_counts += scout_squares(each_lane=each_lane, each_tree=each_tree)

print(total_square_counts)





