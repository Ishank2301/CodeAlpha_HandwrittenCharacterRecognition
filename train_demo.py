"""Export a compact scikit-learn classifier for the browser digit pad."""
import json
from pathlib import Path
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

X, y = load_digits(return_X_y=True)
train, test, labels, truth = train_test_split(X / 16, y, stratify=y, random_state=42, test_size=0.2)
model = LogisticRegression(max_iter=500, C=3).fit(train, labels)
score = model.score(test, truth)
print(f"Held-out accuracy {score:.3f}")
assert score > 0.90
sample = next(x for x, label in zip(test, truth) if label == 7 and model.predict([x])[0] == 7)
result = dict(weights=model.coef_.round(7).tolist(), bias=model.intercept_.tolist(), sample=sample.tolist())
Path("web/model.json").write_text(json.dumps(result), encoding="utf8")
