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
        check = True
        while check:
            for i in range(len(inventory)-1):
                if value == inventory[i]:
                    count +=1
            check = False
        counts[count] = value
    return counts




print(counts(inventory(aoc_input(test_path))))
