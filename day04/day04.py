with open('day04.txt') as fptr:
    datastr = fptr.read()[0:-1]

# split to list
datalist = datastr.split('\n')

nrow = len(datalist)
ncol = len(datalist[0])

# pad list with empty row above and below
datalist = ['.'*ncol] + datalist + ['.'*ncol]

# pad columns and make a matrix
datamat  = [['.'] + list(dd) + ['.'] for dd in datalist]

# loop over locations
locs = [[-1, -1], [-1, 0], [-1, +1], [0, +1],
        [+1, +1], [+1, 0], [+1, -1], [0, -1]]
nlocs = len(locs)

nremove = 0
while True:
    
    rmlocs = []
    for ii in range(1, nrow+1):
        for jj in range(1, ncol+1):
            nroll = 0
            if datamat[ii][jj] == '@':
                for kk in range(nlocs):
                    if datamat[ii+locs[kk][0]][jj+locs[kk][1]] == '@':
                        nroll = nroll + 1
                if nroll < 4:
                    rmlocs = rmlocs + [[ii, jj]]
                    nremove = nremove + 1

    if len(rmlocs) == 0:
        # exit when there aren't any removed
        break

    for rmloc in rmlocs:
        datamat[rmloc[0]][rmloc[1]] = '.'

    #print(datamat)
    #print(len(rmlocs))
    #input()

print(nremove)

        
