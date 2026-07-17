def abc():
    a = [
        [0,1,1,0,1,0],
        [1,0,1,0,1,0],
        [1,1,2,1,1,1]
    ]

    for i in a:
        for j in i:
            if j == 2:
                print(j)

abc()