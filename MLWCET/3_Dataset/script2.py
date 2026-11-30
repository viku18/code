# Import Module
import os
import sys
import string
ALPHA = string.ascii_letters


# Folder Path
data=sys.argv[1]
print(data)
file1=data + "features_files"
print(file1)
f1 = open("data.txt","a")
file_write=data+'final_label.txt'

# Change the directory
os.chdir(file1)

def read_text_file(file_path):
	with open(file_path,'r') as f:
		#print(file_path)
		x=(os.path.splitext(file_path)[0])
		x1=(os.path.splitext(x)[0])
		print(x1)
		f1.write(x1)
		f1.write(",")
		for line in f:
			if line.startswith(tuple(ALPHA)):
				pass
			elif line == '\n':
				pass
			else:
				tpl = line.split(" ")
				f1.write(tpl[0])
				f1.write(",")
		with open(file_write,'r') as fl:
			for line in fl:
				tpl2= line.split(",")
				#print(tpl2[0])
				if tpl2[0] == x1:
					print(tpl2[0])
					f1.write(tpl2[1])
		f1.write("\n")
# iterate through all file
for file in os.listdir(file1):
	read_text_file(file)