
import numpy 
import pandas as pd
import matplotlib.pyplot as plt

from numpy import array, dot, mean,random,sqrt
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.linear_model import LinearRegression,BayesianRidge
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVR
from sklearn.ensemble import RandomForestRegressor, AdaBoostRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression, SGDRegressor, LassoLars, ElasticNet, Ridge, BayesianRidge
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, r2_score
from sklearn.metrics import mean_squared_error
# importing libraries for polynomial transform
from sklearn.preprocessing import PolynomialFeatures
# for creating pipeline
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn import neighbors
from sklearn.linear_model import Ridge
from tqdm import tqdm_notebook
from random import randint

numpy.random.seed(123)

train=pd.read_csv('final_training_data.txt')
test=pd.read_csv('final_testing_data.csv')

print(train.shape)
print(test.shape)

train.drop(columns=train.columns[0], axis=1, inplace=True)
test.drop(columns=test.columns[0], axis=1, inplace=True)

x=[]
x1=[]
# Get all Column Header Labels as List
for column_headers in train.columns: 
    #print(column_headers)
    x.append(column_headers)

# Get all Column Header Labels as List
for column_headers in test.columns: 
    #print(column_headers)
    x1.append(column_headers)

X_train = train.iloc[:, 0:train.shape[1]-1]
label=train[x[-1]]
X_test = test.iloc[:,0:test.shape[1]-1]
label2=test[x1[-1]]

X_train, X_val, y_train, y_val = train_test_split(X_train, label, test_size=0.20, random_state=1)

scaler=StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_val_scaled = scaler.transform(X_val)
X_test_scaled = scaler.transform(X_test)

scaler1=StandardScaler()
Y_scaled_train = scaler1.fit_transform(y_train.values.reshape(-1, 1)).ravel()
Y_scaled_val = scaler1.transform(y_val.values.reshape(-1, 1)).ravel()
Y_scaled_test = scaler1.transform(label2.values.reshape(-1,1)).ravel()

logmodel = [LinearRegression(),  SVR(kernel='linear') , SVR(kernel='rbf') , DecisionTreeRegressor(max_depth=None,
            max_features='auto',
            min_samples_leaf=8,
            min_samples_split=10), RandomForestRegressor(), neighbors.KNeighborsRegressor(n_neighbors=20), Ridge(alpha=0.5), BayesianRidge()]

for model in logmodel:
  #model.fit(X_train,Y_scaled_train)
  model.fit(X_train_scaled,Y_scaled_train)
  #prediction = model.predict(X_test)
  prediction = model.predict(X_test_scaled)
  #print(prediction)
  #prediction = minmax_scaler.inverse_transform(prediction.reshape(-1, 1))
  prediction = scaler1.inverse_transform(prediction.reshape(-1, 1))
  #print(prediction)
  #acc = mean_squared_error(label2, prediction)
  acc = mean_squared_error(Y_scaled_test, prediction)
  print(model)
  print('MSE: %.3f' % acc)
  print(label2.shape)
  print(prediction.shape)
  prediction=prediction.flatten()
  print(prediction)
  #print((label2-prediction)*100/label2)