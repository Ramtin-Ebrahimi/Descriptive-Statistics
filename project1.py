import numpy as np
import pandas as pd

# ---------------------------------------------------------------
data = pd.DataFrame({  
    'Name': ['Ali','Ahmad','Sara','Reza','Narges'], 
    'Age': [25,30,22,35,28],
    'Height': [174,191,168,178,159],
    'Weight': [69,88,65,94,57], 
    'Gender': ['Male','Male','Female','Male','Female'], 
    'Hobby': ['Music','Sports','Movies','History','Travel'], 
    'City': ['Tehran','Shiraz','Esfahan','Tabriz','Mashhad'], 
    'Education': ['Bachelor','Master','PhD','Bachelor','Master'], 
    'MaritalStatus': ['Single','Married','Single' ,'Married' ,'Single'],  
})
# ---------------------------------------------------------------
def data_median(data,column):
    return f'{column}: {np.median(data[column])}'

print('Median', 50*'-')
print(data_median(data, 'Age'))
print(data_median(data, 'Weight'))

def data_mean(data,column):
    return f'{column}: {np.mean(data[column])}'

print('Mean', 50*'-')
print(data_mean(data, 'Age'))
print(data_mean(data, 'Weight'))

# ---------------------------------------------------------------
def data_mode(data,column):
    return f'{column}: {data[column].mode()[0]}'

print('Mode', 50*'-')
print(data_mode(data, 'Height'))
print(data_mode(data, 'Gender'))
print(data_mode(data, 'Education'))

# ---------------------------------------------------------------
def data_range(data,column):
    return f'{column}: {np.ptp(data[column])}'

print('Range', 50*'-')
print(data_range(data, 'Age'))
print(data_range(data, 'Height'))
print(data_range(data, 'Weight'))

# ---------------------------------------------------------------
def data_var(data,column):
    return f'{column}: {np.var(data[column])}'

print('Variance', 50*'-')
print(data_var(data, 'Age'))
print(data_var(data, 'Height'))
print(data_var(data, 'Weight'))

def data_std(data,column):
    return f'{column}: {np.std(data[column]).round(2)}'

print('Standard Deviation', 50*'-')
print(data_std(data, 'Age'))
print(data_std(data, 'Height'))
print(data_std(data, 'Weight'))

# ---------------------------------------------------------------
def data_percentile(data,column):
    q1 = np.percentile(data[column],25)
    q2 = np.percentile(data[column],50)
    q3 = np.percentile(data[column],75)
    return f'{column}: [q1: {q1} - q2: {q2} - q3: {q3}]'

print('Percentile', 50*'-')
print(data_percentile(data, 'Age'))
print(data_percentile(data, 'Height'))
print(data_percentile(data, 'Weight'))

# ---------------------------------------------------------------
def data_qr(data, column):
    q1 = np.percentile(data[column],25)
    q3 = np.percentile(data[column],75)
    qr = q3 - q1
    return f'{column}: {qr}'

print('IQR', 50*'-')
print(data_qr(data, 'Age'))
print(data_qr(data, 'Height'))
print(data_qr(data, 'Weight'))