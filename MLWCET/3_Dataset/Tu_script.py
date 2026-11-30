import sys
import os
import string
ALPHA = string.ascii_letters

path=sys.argv[1]
#file1='data.txt'
#full_path1=os.path.join(path,file1)
#os.chdir(path)
f=open('data.txt',"a")
f.write("Benchmark_Name")
f.write(",")
#os.chdir(path)
os.system("pwd")
with open('xor.txt','r') as fh:
	for line in fh:
		if line.startswith(tuple(ALPHA)):
			pass
		elif line == '\n':
			pass
		else:
			tpl = line.split(" ")
			f.write(tpl[2])
			f.write(",")
	f.write("Execution Time \n")