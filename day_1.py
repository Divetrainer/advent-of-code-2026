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
