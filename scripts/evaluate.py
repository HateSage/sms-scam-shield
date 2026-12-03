"""Evaluate the existing ML pipeline without changing the deployed model."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
import pandas as pd
import sklearn
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
from sklearn.model_selection import train_test_split
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from app.model import build_pipeline


def evaluate(root=ROOT):
    paths = [root / 'data/sms_spam_collection.tsv', root / 'data/nigeria_scam_samples.csv']
    uci = pd.read_csv(paths[0], sep='\t', names=['label','text'], quoting=3)
    local = pd.read_csv(paths[1])
    uci['label'] = uci['label'].map({'ham':0,'spam':1})
    local['label'] = local['label'].map({'ham':0,'scam':1})
    def clean(df):
        df = df.dropna(subset=['label','text']).copy()
        df['key'] = df.text.str.casefold().str.split().str.join(' ')
        df = df[df.key.ne('')]
        conflicts = df.groupby('key').label.nunique()
        return df[~df.key.isin(conflicts[conflicts>1].index)].drop_duplicates('key')
    uci_clean = clean(uci)
    local_clean = clean(local)
    local_clean = local_clean[~local_clean.key.isin(uci_clean.key)]
    train, test = train_test_split(uci_clean, test_size=.2, random_state=42, stratify=uci_clean.label)
    assert not set(train.key) & set(test.key)
    model = build_pipeline().fit(train.text, train.label)
    def score(df):
        p = model.predict_proba(df.text)[:,1]
        pred = (p >= .5).astype(int)
        return {'size':len(df), 'report':classification_report(df.label,pred,labels=[0,1],target_names=['ham','positive'],output_dict=True,zero_division=0), 'confusion_matrix':confusion_matrix(df.label,pred,labels=[0,1]).tolist(), 'roc_auc':float(roc_auc_score(df.label,p)) if df.label.nunique()==2 else None}
    return {'scope':'ML only; no rules or Gemini; not the deployed full-data model', 'seed':42,'threshold':.5,'sklearn':sklearn.__version__,'pandas':pd.__version__,'dataset_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},'raw_rows':{'uci':len(uci),'local':len(local)},'train_size':len(train),'uci_holdout':score(test),'local_external_check':score(local_clean) if len(local_clean) else None}

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=ROOT/'reports/evaluation.json')
    args=parser.parse_args()
    result=evaluate()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))
