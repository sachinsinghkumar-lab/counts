arrr = [1, 0, 0, 1, 0, 0, 0, 1,0,0,0,0,0,1,1,0]

cout = 0
max_cout = 0

for num in arrr:
    if num == 0:
        cout += 1
        if cout > max_cout:
            max_cout = cout
    else:
        cout = 0

print(max_cout)
