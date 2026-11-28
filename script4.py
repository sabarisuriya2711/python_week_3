indian=["samosa","idly","dosa"]
chinese=["noodles","fried rice","chicken rice"]
italian=["pasta","egg soup","pizza"]
dish=input("Enter a dish: ")
if dish in indian:
    print("indian")
elif dish in chinese:
    print("chinese")
elif dish in italian:
    print("italian")
else:
    print("dish not founded")
