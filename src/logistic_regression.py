from preprocess import X_train, X_test, y_train, y_test
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

lr_model = LogisticRegression(max_iter= 1000)
lr_model.fit(X_train, y_train)
y_pred = lr_model.predict(X_test)

lr_model.score(X_test, y_test)



def store_lr():
    store_results = classification_report(y_test, y_pred)
    return store_results
store_lr()

lr_results = store_lr()

#analyze model

print(lr_model.coef_)