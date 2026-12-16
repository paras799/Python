d1 = {10:100,20:200,30:600,40:100,50:300,60:600}

ans_d = {}

for i in d1:
    if d1[i] in ans_d:
        ans_d[d1[i]] += 1
    else:
        ans_d[d1[i]] = 1
        
print(ans_d)