d1 = {10:102,20:50,30:55}
d2 = {20:102,66:87}

for i in d2 :
    if i in d1:
        d1[i] = d2[i]+d1[i]
    else:
        d1[i] = d2[i]

print(d1)