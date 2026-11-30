# Import Module
import os
import sys
import string
import codecs
import pandas as pd
import numpy as np
import math
ALPHA = string.ascii_letters

path="/Users/viku/Documents/GPU_WCET/code/rtx_code/features"

#path="/Users/viku/Documents/GPU_WCET/code/rtx_code"
#path = sys.argv[1]
#path1=os.path.join(path,"features")

f1 = open("/Users/viku/Documents/GPU_WCET/code/rtx_code/data.txt","a")
#file1='data.txt'
#file1_path=os.path.join(path,file1)
#f1=open(file1_path,"a")

f2 = open("/Users/viku/Documents/GPU_WCET/code/rtx_code/final_data.txt","a")
#file2='final_data.txt'
#file2_path=os.path.join(path,file2)
#f2=open(file2_path,"w")

# Change the directory
os.chdir(path)
#os.chdir(path1)


def read_text_file(file_path):
	with codecs.open(file_path,'r', encoding='utf-8',errors='ignore') as f:
		print(file_path)
		c=0
		for line in f:
			tpl = line.split(" ")
			if tpl[len(tpl)-2]=='Stream':
				if c==0:
					pass
				else:
					f1.write("\n")
				c=c+1
				#f1.write(tpl[2].strip().rstrip(','))
				y=tpl[2].strip().rstrip(',')
				#print(y)
				l=len(y)
				x=y.rfind('(')
				#print(y[:x])
				#print(x)
				if x>0:
					f1.write(y[:x])
					f1.write(",")
				else:
					f1.write(y)
					f1.write(",")
				#f1.write(x)
				#f1.write(",")

			for x in tpl:
				if x.startswith('dram') or x.startswith('l1tex') or x.startswith('smsp') or x.startswith('lts') or x.startswith('pcie') or x.startswith('sm__pipe') :
					#f1.write(x.strip())
					#f1.write(",")
					#print(type(tpl[len(tpl)-1].strip()))
					if tpl[len(tpl)-1].strip() == '0' or tpl[len(tpl)-1].strip() == "n/a" or tpl[len(tpl)-1].strip() == "nan":
						f1.write('0.01')
						f1.write(",")
					else:
						f1.write(tpl[len(tpl)-1].strip())
						f1.write(",") 
		f1.write("\n")
		
	df=pd.read_csv("/Users/viku/Documents/GPU_WCET/code/rtx_code/data.txt")
	df = df.drop(df.columns[0], axis=1)
	array = df.values
	l2=[0]*array.shape[1]
	sum=0
	result=[]
	for row in array:
		l1=[]
		#print(row)
		print("hi")
		for ele in row:
			if math.isnan(ele):
				l1.append(0.0)
			else:
				l1.append(ele)
		result=[x+y for x,y in zip(l1,l2)]
		l2=result
	#print(len(result))
	#print(result)
	for i in result:
		if i==0.0:
			f2.write('0.01')
			f2.write(",")
		else:
			f2.write(str(round(i,2)))
			f2.write(",")
	f2.write("\n")
	#os.remove("/Users/viku/Documents/GPU_WCET/code/rtx_code/data.txt")
	#os.system("python3 /Users/viku/Documents/GPU_WCET/code/rtx_code/features_name_extraction.py")	

# iterate through all file
for file in os.listdir(path):
	read_text_file(file)