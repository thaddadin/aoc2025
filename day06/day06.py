with open('day06.txt') as fptr:
    datastr = fptr.read()[0:-1]

datalist = datastr.split('\n')

datamat = [[int(ddd) for ddd in dd.split()] for dd in datalist[0:-1]]
cmdlist = datalist[-1].split()

ncol = len(cmdlist)
nrow = len(datamat)

count = 0
for ii in range(ncol):
    partial = int(cmdlist[ii]=='*')
    for jj in range(nrow):
        if cmdlist[ii]=='*':
            partial = partial * datamat[jj][ii]
        else:
            partial = partial + datamat[jj][ii]
    count = count + partial
    print(partial)
print(count)

datatrmat  = []
datatrline = []
for ii in range(len(datalist[0])):
    tmp = ''
    for jj in range(len(datalist[0:-1])):
        tmp = tmp + datalist[jj][ii]
    if tmp.isspace():
        datatrmat = datatrmat + [datatrline]
        datatrline = []
    else:
        datatrline = datatrline + [int(tmp)]
datatrmat = datatrmat + [datatrline]

count = 0
for ii in range(ncol):
    partial = int(cmdlist[ii]=='*')
    for jj in range(len(datatrmat[ii])):
        if cmdlist[ii]=='*':
            partial = partial * datatrmat[ii][jj]
        else:
            partial = partial + datatrmat[ii][jj]
    count = count + partial
    print(partial)
print(count)

