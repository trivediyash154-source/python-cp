import numpy as np, pandas as pd, joblib, os
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def make_data(n=15000, seed=42):
    rng = np.random.RandomState(seed)
    nf  = int(n * .03)
    ng  = n - nf
    sh  = rng.uniform(-4, 4, 28)
    gX  = np.column_stack([rng.uniform(0,172800,ng), rng.randn(ng,28), np.abs(rng.exponential(80,ng))])
    fX  = np.column_stack([rng.uniform(0,172800,nf), rng.randn(nf,28)*1.5+sh, np.abs(rng.exponential(300,nf))])
    X   = np.vstack([gX, fX])
    y   = np.array([0]*ng + [1]*nf)
    cols = ['Time'] + [f'V{i}' for i in range(1,29)] + ['Amount', 'Class']
    df  = pd.DataFrame(np.column_stack([X, y]), columns=cols)
    return df.sample(frac=1, random_state=seed).reset_index(drop=True)

os.makedirs('model',   exist_ok=True)
os.makedirs('dataset', exist_ok=True)

csv = 'dataset/credit_card_data.csv'
df  = pd.read_csv(csv) if os.path.exists(csv) else make_data()
df.to_csv(csv, index=False)
print(f'Dataset: {len(df)} rows  ({int(df["Class"].sum())} fraud)')

cols = ['Time'] + [f'V{i}' for i in range(1,29)] + ['Amount']
X, y = df[cols].values, df['Class'].values

sc  = StandardScaler()
Xs  = sc.fit_transform(X)
Xt, Xv, yt, yv = train_test_split(Xs, y, test_size=.2, random_state=42, stratify=y)

clf = RandomForestClassifier(150, random_state=42, n_jobs=-1, class_weight='balanced')
clf.fit(Xt, yt)
print(f'Accuracy: {accuracy_score(yv, clf.predict(Xv))*100:.2f}%')

joblib.dump(clf, 'model/fraud_detector.pkl')
joblib.dump(sc,  'model/scaler.pkl')
print('Model saved → model/')
