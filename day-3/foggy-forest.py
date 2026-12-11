import os
from dotenv import load_dotenv
import requests

load_dotenv()

url = "https://adventofcode.com/2026/day/3/input"
response = requests.get(
    url=url,
    cookies={"session": os.getenv("SESSION_COOKIE_VALUE")}
)
response.raise_for_status()

formatted_forest = response.text.splitlines()

rows = len(formatted_forest)
cols = len(formatted_forest[0])

print(f"The forest has {rows} lanes")
print(f"Each lane has {cols} trees")


def scout_squares(each_lane, each_tree):
    square_counts = 0

    first_row = each_lane
    first_col = each_tree

    for second_row in range(first_row, rows):
        for second_col in range(first_col + 1, cols):

            if formatted_forest[second_row][second_col] != "#":
                continue

            # Calculate displacement
            dr = second_row - first_row
            dc = second_col - first_col

            # Rotate 90 degrees to find the third tree
            third_row = second_row + dc
            third_col = second_col - dr

            # Rotate 90 degrees to find the fourth tree
            fourth_row = first_row + dc
            fourth_col = first_col - dr

            # Check whether both corners are inside the forest
            if (
                0 <= third_row < rows
                and 0 <= third_col < cols
                and 0 <= fourth_row < rows
                and 0 <= fourth_col < cols
            ):
                # Check whether both corners contain trees
                if (
                    formatted_forest[third_row][third_col] == "#"
                    and formatted_forest[fourth_row][fourth_col] == "#"
                ):
                    square_counts += 1

    return square_counts


total_square_counts = 0

for each_lane in range(rows):
    for each_tree in range(cols):
        if formatted_forest[each_lane][each_tree] == "#":
            total_square_counts += scout_squares(
                each_lane, each_tree
            )

print(total_square_counts)