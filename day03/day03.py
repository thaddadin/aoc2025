with open('day03.txt') as fptr:
    datastr = fptr.read()[0:-1]

datalist = datastr.split('\n')
ndata    = len(datalist)

count = 0
non   = 12 # number of batteries that can be turned on
for ii in range(ndata):

    #print(datalist[ii])
    
    # loop over lines
    ndigit = len(datalist[ii])

    maxval = [-1]*non
    maxidx = -1
    for jj in range(non):
        
        for kk in range(maxidx+1, ndigit-(non-jj-1)):

            currval = int(datalist[ii][kk])
            
            if currval > maxval[jj]:
                maxval[jj] = currval
                maxidx     = kk

            #print('jj        =%i' % jj)
            #print('kk        =%i' % kk)
            #print('maxval[%02i]=%i' % (jj, maxval[jj]))
            #print('maxidx    =%i' % maxidx)
            #input()

    #print(maxval)
    for jj in range(non):
        count = count + maxval[jj]*10**(non-1-jj)
            
#    firstmax = -1
#    firstidx = -1
#    for jj in range(ndigit-1):
#
#        if int(datalist[ii][jj]) > firstmax:
#            firstmax = int(datalist[ii][jj])
#            firstidx = jj
#
#    secondmax = -1
#    for jj in range(firstidx+1, ndigit):
#
#        if (int(datalist[ii][jj]) > secondmax):
#            secondmax = int(datalist[ii][jj])
#
#
#    count = count + firstmax*10+secondmax
#

print(count)
