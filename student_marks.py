import pandas as pd
dataset=pd.read_csv('student-marks.csv').values

print(dataset)

import numpy as np
avarage=np.mean(dataset[:,1:4],axis=1)
avarage = np.array(avarage)
avarage = avarage.reshape(-1,1)

print(avarage)

def findGrade(mark):
    if (mark>75 ):
        grade='A'
    elif (mark>65):
        grade='B'
    elif (mark>50):
        grade='C'
    elif (mark>35):
        grade='S'
    else:
        grade='F'
    return grade

mathsGrade = np.array([findGrade(i) for i in dataset[:,1]])
mathsGrade = mathsGrade.reshape(-1,1)
print(mathsGrade)

physicsGrade = np.array([findGrade(i) for i in dataset[:,2]])
physicsGrade = physicsGrade.reshape(-1,1)
print(physicsGrade)

chemistryGrade = np.array([findGrade(i) for i in dataset[:,3]])
chemistryGrade =chemistryGrade.reshape(-1,1)
print(chemistryGrade)

dataset = np.append(dataset,mathsGrade,axis=1)
dataset = np.append(dataset,physicsGrade,axis=1)
dataset = np.append(dataset,chemistryGrade,axis=1)
dataset = np.append(dataset,avarage,axis=1)

print(dataset)

np.save('new-dataset',dataset)

df = pd.DataFrame(data=dataset,columns=['name','m-marks','p-marks','c-marks','m-grade','p-grade','c-grade','avarage'])
print(df)

df.to_csv('new_dataset.csv',index=False)