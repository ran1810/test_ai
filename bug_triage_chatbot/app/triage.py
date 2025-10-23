import pickle

with open('app/model.pkl', 'rb') as f:
    vectorizer, model = pickle.load(f)

TEAM_MAP = {
    'login': 'Backend Team',
    'error': 'Backend Team',
    'UI': 'Frontend Team',
    'tooltip': 'UX Team',
    'SQL': 'Database Team',
    'timeout': 'Database Team',
    'authentication': 'Security Team'
}

def classify_severity(description):
    X = vectorizer.transform([description])
    return model.predict(X)[0]

def recommend_team(description):
    for keyword, team in TEAM_MAP.items():
        if keyword.lower() in description.lower():
            return team
    return 'General Team'
