x = [1, 2, 3, 4, 5]
print(max(x))

x = [-35234532, 1324534, 23453252, -3425545, 4 ,23452523, 389675486345, 0]
m = float('-inf')
for i in range(len(x)):
    if m < x[i]:
        m = x[i]
print(m)