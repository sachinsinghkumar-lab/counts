arr = [1,1,1,0,0,1,0,1,1,1,1,0,1]
count = 0
max_count = 0   

for i in range(len(arr)):
    if arr[i] == 1:
        count = count + 1

    else:
        print("no count")

        if max_count < count    :
            max_count = count
        else:
            count = 0

input("this will see the total nuymber of consecuitve 1s in a set array. press enter to continue.")
print(arr,"is the array")
print("max countiung is" , max_count)
    

