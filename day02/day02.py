with open('day02.txt') as fptr:
    datastr = fptr.read()[0:-1]

startstop = [dd.split('-') for dd in datastr.split(',')]
nstartstop = len(startstop)

#count = 0
#for ii in range(nstartstop):
#
#    ss = startstop[ii]
#
#    for jj in range(int(ss[0]), int(ss[1])+1):
#
#        strjj = str(jj)
#        lenstrjj = len(strjj)
#
#        if (lenstrjj % 2 == 0):
#            if strjj[0:lenstrjj//2] == strjj[lenstrjj//2::]:
#                #print('strjj=%s' % strjj)
#                count = count + jj
#                #input()
#
#print(count)

count = 0
for ii in range(nstartstop):

    currstartstop = startstop[ii]

    for jj in range(int(currstartstop[0]), int(currstartstop[1])+1):

        strjj = str(jj)
        lenstrjj = len(strjj)
        #print(strjj)
        for step in range(1, lenstrjj//2+1):

            if (lenstrjj % step) != 0:
                continue

            first = strjj[0:step]
            #print(first)
            passing = True
            for ss in range(step, lenstrjj, step): 
           
                if first != strjj[ss:ss+step]:
                    passing = False
                    break

            if passing:
                #print('strjj=%s' % strjj)
                count = count + jj
                #input()
                break
print(count)
