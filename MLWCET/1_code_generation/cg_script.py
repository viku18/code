import os
import sys
import string



data = sys.argv[1]
path = sys.argv[2]
x=os.path.split(data)
file_name=x[1]
#print(file_name)
#print(data)
#print(path)
file1='label.txt'
file3='final_label.txt'
full_path1=os.path.join(path,file1) 
full_path3=os.path.join(path,file3) 
f1 = open(full_path1,"a")
f3 = open(full_path3,"a")

count=10
#os.system("pwd")
#os.chdir(path)
for i in range(count):
	os.system("gcc -Wall -o out %s" %data)
	os.system("./out > et2.txt")
	with open('et2.txt','r') as f2:
		for line in f2:
			f1.write(line)
			

f1.close()
with open(full_path1,'r') as f4:
	lis=[]
	for line in f4:
		line=line.strip()
		lis.append(line)
	s=0
	for x in lis:
		s=s+int(x)
	avg=s/count
	f3.write(file_name)
	f3.write(",")
	f3.write(str(avg))
	f3.write("\n")
os.remove("label.txt")
os.system("touch label.txt")

