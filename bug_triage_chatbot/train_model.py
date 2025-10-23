import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle

df = pd.read_csv('data/sample_bug_reports.csv')

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['description'])
y = df['severity']

model = LogisticRegression()
model.fit(X, y)

with open('app/model.pkl', 'wb') as f:
    pickle.dump((vectorizer, model), f)
