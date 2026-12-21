from glob import glob;from re import findall
f=glob('/input/*')[0];open('/output/'+f[7:-2]+'out','w').write(str(sum(map(int,findall(rb'took=(\d{1,30})ms',open(f,'rb').read())))))
