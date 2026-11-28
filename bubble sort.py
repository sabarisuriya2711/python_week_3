def bubble_sort(element):
 size = len(element)
 for i in range(size-1):
    # swapped = False
    for j in range(size - 1 -i):
        if element[j] > element[j+1]:
            tmp = element[j]
            element[j] = element[j+1]
            element[j+1] = tmp
        # swapped = True

    # if not swapped:
    #     break


if __name__ == '__main__':

    # element = [45,87,87,8,27,11,9]
    # element = [1,2,4]
    element = ["suriya","varsha","viha","harish","vashali","ajith","sudhan","deepa"]
    bubble_sort(element)
    print(element)

