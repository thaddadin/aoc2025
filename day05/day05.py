def combineranges(rangex, rangey):

    if rangey[1] < rangex[0]:
        # rangey completly below rangex
        return rangey, rangex
    
    else:
        if (rangey[1] <= rangex[1]):
            
            if (rangey[0] < rangex[0]):
                # rangey stradles lower edge of rangex
                return [rangey[0], rangex[1]]
            
            else:
                # rangey is completly within rangex
                return rangex
        else:

            if (rangey[0] >= rangex[0]):

                if (rangey[0] <= rangex[1]):
                    # rangey straddles upper edge of rangex
                    return [rangex[0], rangey[1]]

                else:
                    # rangey is completly above rangex
                    return rangex, rangey

            else:
                # rangey completly contains rangex
                return rangey

with open('day05.txt') as fptr:
    datastr = fptr.read()[0:-1]

rangestr, idstr = datastr.split('\n\n')

rangelist = [[int(rrr) for rrr in rr.split('-')] for rr in rangestr.split('\n')]
idlist = [int(ii) for ii in idstr.split('\n')]

nid = len(idlist)
nrange = len(rangelist)

count = 0
for ii in range(nid):

    currid = idlist[ii]

    for jj in range(nrange):

        currange = rangelist[jj]

        if (currid >= currange[0]) and (currid <= currange[1]):
            #print(currid)
            #print(currange)
            count = count + 1
            break
print('part1: %i' % count)

ii = 0
while ii < len(rangelist):
    jj = ii+1
    while jj < len(rangelist):
        combined = combineranges(rangelist[ii], rangelist[jj])
        if isinstance(combined, tuple):
            # no overlap go to next jj
            # increment jj
            jj = jj + 1
        else:
            # overlap, rm jj, and replace ii
            rangelist[ii] = combined
            rangelist.pop(jj)
            # start over with jj
            jj = ii + 1
    ii = ii + 1

count = 0
for ii in range(len(rangelist)):
    count = count + (rangelist[ii][1]-rangelist[ii][0]+1)
    
print('part2: %i' % count)
