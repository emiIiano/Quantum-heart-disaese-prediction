import preprocess
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report
from preprocess import X_train, X_test, y_train, y_test, X

dtc = DecisionTreeClassifier()

dtc.fit(X_train,y_train)

y_pred = dtc.predict(X_test)

def store_dtc():
    store_results = classification_report(y_test, y_pred)
    return store_results
store_dtc()

dtc_results = store_dtc()

'''
#what has the biggest impacts on the model
dtc.feature_importances_

features = pd.DataFrame(dtc.feature_importances_, index = X.columns)

features.head(14)
#to see importance: print(features)

'''

