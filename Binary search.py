from decorator import time_it
@time_it
def linear_search(num_list,num_find):
    for index,element in enumerate(num_list):
        if element == num_find:
            return index
    return -1
@time_it
def binary_search(num_list,num_find):
    left_index = 0
    right_index = len(num_list)-1
    mid_index = 0
    while left_index <= right_index:
        mid_index = (right_index + left_index)//2
        mid_num = num_list[mid_index]
        if mid_num == num_find:
            return mid_index
        elif mid_num < num_find:
            left_index = mid_index + 1
        else:
            right_index = mid_index - 1

    return -1

def binary_search_recursive(num_list,num_find, left_index,right_index):
    if right_index < left_index:
        return -1
    mid_index = (right_index + left_index)//2
    mid_num = num_list[mid_index]
    if mid_num == num_find:
            return mid_index
    elif mid_num < num_find:
            left_index = mid_index + 1
    else:
            right_index = mid_index - 1

    return binary_search_recursive(num_list,num_find, left_index,right_index)

if __name__=="__main__":
    num_list = [8,9,11,27,56,66,77,88,99]
    num_find = 89898
    index = binary_search_recursive(num_list,num_find, 0,len(num_list)-1)


    # index = linear_search(num_list,num_find)
    # index = binary_search(num_list,num_find)
    print(f"NUmber found at index {index} using binary search")