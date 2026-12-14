
arr = [1,2,40,0,0,1,0,4]
j = 0

for value in arr:
    if value != 0:
        arr[j]  = value
        j += 1

for i in range(j,len(arr)):
    arr[i] = 0

print(arr)


