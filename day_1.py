# take the list of inputs (numbers)
# count the occurance
# take the 3 highest ones
# multiply them together
#
# read from file
# loop through list and create a dictionary key value pair
# find top 3 keys with the highest values
# multiply keys
# return output
#
#

test_path = 'day1_resources/test_cases'
path = 'day1_resources/cases'

def aoc_input(path):
    with open(path) as f:
        file_contents = f.read().split()
        return file_contents

def inventory(inventory_list):
    normalized_inv = []
    for i in inventory_list:
        normalized_inv.append(int(i))
    return sorted(normalized_inv)

def counts(inventory):
    counts = {}
    for inv in inventory:
        count = 0
        value = inv
        for i in range(len(inventory)-1):
            if value == inventory[i]:
                count +=1
        counts[value] = count
    return counts

def solution(counts):
    top3_keys = []
    top3_values = []
    for key, value in counts.items():
        if value < 3:
            top3_keys.append(key)
            top3_values.append(value)
    return top3_keys, top3_values

## for the solution
# you have to change the value search to be:
#   >5 for most boxes
#   <3 for the least boxes

print(solution(counts(inventory(aoc_input(path)))))
