import requests
from dotenv import load_dotenv
import os
import math

url = "https://adventofcode.com/2026/day/1/input"

load_dotenv()

response = requests.get(
        url,
        cookies={"session": os.getenv("SESSION_COOKIE_VALUE")}
    )
response.raise_for_status()

data_list = [int(num) for num in response.text.splitlines()]
max_num = max(data_list)
min_num = min(data_list)

# Using bucket sort (the numbers range from 100 to 999)
buckets = [0] * 1000

for index_num in range(len(data_list)):
    buckets[data_list[index_num]] += 1

print(len(buckets))

i = 0
for j in range(99, len(buckets)):
    for k in range(buckets[j]):
        data_list[i] = j
        i += 1

print(data_list)

# finding the numbers with the most modes
def top_num_modes(num_count):
    num_list = []
    highest_mode = 0
    highest_index = 0
    bucket_list_copy = buckets.copy()

    for i in range(num_count):
        for j in range(99, len(bucket_list_copy)):
            if bucket_list_copy[j] > highest_mode:
                highest_mode = bucket_list_copy[j]
                highest_index = j
        num_list.append(highest_index)
        bucket_list_copy[highest_index] = 0
        highest_mode= 0

    return num_list
print("hi")
print(top_num_modes(3))

result = math.prod(top_num_modes(3))
print(f"The top three nodes' result is: {result}")


'''
Now is the time for finding the least IDs
'''

data_set = set(data_list)

def low_num_nodes(num_count):
    num_list = []
    
    bucket_list_copy = buckets.copy()

    for i in range(num_count):
        lowest_mode = len(data_list) + 1
        lowest_index = 99
        for j in range(99, len(bucket_list_copy)):
            if bucket_list_copy[j] < lowest_mode and j in data_set:
                lowest_index = j
                lowest_mode = bucket_list_copy[j]
        num_list.append(lowest_index)
        bucket_list_copy[lowest_index] = len(data_list) + 1
        
        
    return num_list

result = math.prod(low_num_nodes(3))
print(low_num_nodes(3))
print(result)


















