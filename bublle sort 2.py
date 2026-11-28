def bubble_sort(element,key="transaction_amount"):
 size = len(element)
 for i in range(size -1):
       for j in range(size-1-i):
           if element[j][key] > element[j+1][key]:
               element[j], element[j + 1] = element[j + 1], element[j]
 return element


if __name__ == "__main__":
    element = [
               {"name":"suriya","transaction_amount":1000,"device":"iphone-10"},
               {"name": "deepa", "transaction_amount": 800, "device": "oppo"},
               {"name": "viha", "transaction_amount": 600, "device": "vivo"},
               {"name": "varsha", "transaction_amount": 900, "device": "google pixel"}
               ]

print(bubble_sort(element,key='transaction_amount'))
print(bubble_sort(element,key='name'))
print(bubble_sort(element,key='device'))