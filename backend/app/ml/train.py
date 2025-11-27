# Example: small training script that trains a dummy classifier and saves it
import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def generate_dummy_data(n=2000):
    rng = np.random.RandomState(0)
    X = rng.normal(size=(n,5))
    y = (X[:,0] + X[:,1]*0.5 > 0).astype(int)
    return X, y

def train_and_save(path='model.pkl'):
    X, y = generate_dummy_data()
    X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=0)
    clf = RandomForestClassifier(n_estimators=50, random_state=0)
    clf.fit(X_train, y_train)
    preds = clf.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, preds))
    with open(path, 'wb') as f:
        pickle.dump(clf, f)
    print("Saved model to", path)

if __name__ == '__main__':
    train_and_save()
