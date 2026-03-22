import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle

# dataset load
data = pd.read_excel("soil_dataset.xlsx")
print(data['recommended_crop'].value_counts())

# features
X = data[['ph','moisture']]

# target
y = data['recommended_crop']

# model train
model = DecisionTreeClassifier()
model.fit(X,y)

# save model
pickle.dump(model, open("soil_model.pkl","wb"))

print("Model trained successfully")