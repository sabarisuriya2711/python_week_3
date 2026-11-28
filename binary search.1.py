def linear_search(num_list,num_find):
    for index,element in enumerate(num_list):
        if element == num_find:
            return index
    return -1

def binary_search(num_list,num_find):
    left_index = 0
    right_index = len(num_list)-1
    mid_index = 0

    while left_index <= right_index:
     mid_index = (left_index + right_index) // 2
     mid_num = num_list[mid_index]
     if mid_num == num_find:
         return mid_index
     if mid_num < num_find:
         left_index = mid_index + 1
     else:
         right_index = mid_index - 1
    return -1

def all_occurrences(num_list,num_find):
    index = binary_search(num_list,num_find)
    if index == -1:
        return []
#     first index
    first_index = index
    while first_index > 0 and num_list[first_index -1] == num_find:
        first_index = first_index - 1

    indices = []

    while first_index < len(num_list) and num_list[first_index] == num_find:
        indices.append(first_index)
        first_index = first_index + 1
    return indices


if __name__=="__main__":
    num_list = [1,4,6,9,11,15,15,15,17,21,34,34,56]
    num_find = 15
    # index = linear_search(num_list,num_find)
    # index = find_all_occurances(num_list,num_find)
    indices = all_occurrences(num_list,num_find)
    print(f"{num_find} found at index {indices} in search")