import preprocess
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report
from sklearn.ensemble import RandomForestClassifier
from preprocess import X_train, X_test, y_train, y_test, X

rf_model = RandomForestClassifier()
rf_model.fit(X_train, y_train)

y_pred = rf_model.predict(X_test)

rf_score = rf_model.score(X_test, y_test)


def store_rf():
    store_results = classification_report(y_test, y_pred)
    return store_results
store_rf()

rf_results = store_rf()



#importances
'''
rf.feature_importances_

features = pd.DataFrame(rf.feature_importances_, index = X.columns)

features.head(14)

'''

