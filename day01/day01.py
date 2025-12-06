with open('day01.txt') as fptr:
    datastr = fptr.read()

datalist = datastr.split('\n')[0:-1]
dataint  = [int(dd[1::]) for dd in datalist]
datacmd  = [dd[0] for dd in datalist]
ndata    = len(datalist)

value = 50
count1 = 0
for ii in range(ndata):

    if datacmd[ii] == 'L':
        value = (value - dataint[ii]) % 100
    else:
        value = (value + dataint[ii]) % 100

    if value == 0:
        count1 = count1 + 1

print(count1)

value = 50
count2 = 0
for ii in range(ndata):

    if value == 0:
        start0 = 1
    else:
        start0 = 0

    if datacmd[ii] == 'L':
        value = (value - dataint[ii])
    else:
        value = (value + dataint[ii])

    looped = value // 100

    value  = value - looped * 100

    if datacmd[ii] == 'L':
        if value == 0:
            # move negative, and land on 0
            step = abs(looped) + 1 - start0
        else:
            # move negative, and don't land on 0
            step = abs(looped) - start0
    else:
        if value == 0:
            # move positive, and land on 0
            step = abs(looped)
        else:
            # move positive, and don't land on 0
            step = abs(looped)

    count2 = count2 + step
    #print('value=%i' % value)
    #print('count2=%i' % count2)
    #input()

print(count2)
