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
total_distance = 0
continuous_search = 0
waypoint_index = 0

program_instructions = list(response.text.strip())

for program_letter in program_instructions:
   
    each_letter_distance = 0
    
    while True:
        continuous_search += 1
        waypoint_index = continuous_search % 6
        each_letter_distance += 1
        if program_letter == WAYPOINT[waypoint_index]:
            break
    total_distance += each_letter_distance

print(total_distance)


# for the furthest distance

def reorder_program(instructions):
    rearragned_program = []
    letter_dict = {"r": 0, "v": 0, "b": 0, "g": 0, "y": 0, "o": 0}

    for each_letter in instructions:
        letter_dict[each_letter] += 1

    for each_letter_dict in letter_dict:
        print(each_letter_dict)
        for each_letter_freq in range(letter_dict[each_letter_dict]):
            rearragned_program.append(each_letter_dict)

    return rearragned_program

program_instructions = reorder_program(list(response.text.strip()))
print(program_instructions)

WAYPOINT = list("roygbv")
total_distance = 0
continuous_search = 0
waypoint_index = 0

for program_letter in program_instructions:
   
    each_letter_distance = 0
    
    while True:
        continuous_search += 1
        waypoint_index = continuous_search % 6
        each_letter_distance += 1
        if program_letter == WAYPOINT[waypoint_index]:
            break
    total_distance += each_letter_distance
    


print(total_distance)



