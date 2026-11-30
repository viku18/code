# Import Module
import os
import sys
import string
import codecs
import pandas as pd
import numpy as np
import math
ALPHA = string.ascii_letters

f=open("/Users/viku/Documents/GPU_WCET/code/rtx_code/data_test.txt","w")

test = pd.read_csv('/Users/viku/Documents/GPU_WCET/code/rtx_code/train.csv')
print(test.head)

#train.drop(columns=train.columns[0], axis=1, inplace=True)
test.drop(columns=test.columns[0], axis=1, inplace=True)

x=[]
x1=[]
# Get all Column Header Labels as List
#for column_headers in train.columns: 
    #print(column_headers)
#    x.append(column_headers)

# Get all Column Header Labels as List
for column_headers in test.columns: 
    #print(column_headers)
    x1.append(column_headers)

#X_train = train.iloc[:, 0:train.shape[1]-1]
#label=train[x[-1]]
X_test = test.iloc[:,0:test.shape[1]-1]
label2=test[x1[-1]]

max=999999.0
for index,row in X_test.iterrows():
  for x in row:
    if x>=max:
      f.write(str(max))
      f.write(",")
    else:
    	f.write(str(x))
    	f.write(",")
  f.write("\n")