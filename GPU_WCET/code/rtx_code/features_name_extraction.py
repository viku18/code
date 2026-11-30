import sys
import os
import string
ALPHA = string.ascii_letters

#path = sys.argv[1]
#file1='data.txt'
#file1_path=os.path.join(path,file1)
#f=open(file1_path,"w")

f=open("/Users/viku/Documents/GPU_WCET/code/rtx_code/data.txt","w")
#print("hello")
f.write("kernel_Name")
f.write(",")

#file2 = 'a.txt'
#file2_path=os.path.join(path,file2)
with open('/Users/viku/Documents/GPU_WCET/code/rtx_code/a.txt') as fh:
	for line in fh:
		tpl=line.split(" ")
		for x in tpl:
			if x.startswith('dram') or x.startswith('l1tex') or x.startswith('smsp') or x.startswith('lts') or x.startswith('pcie') or x.startswith('sm__pipe') :
				f.write(x.strip())
				f.write(",")
	f.write("Execution Time \n")
