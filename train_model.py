import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# 1. Read the data
df = pd.read_csv("fake_job_postings.csv")
df = df.fillna("")

# 2. Join the text columns into one
df["text"] = df["title"] + " " + df["company_profile"] + " " + df["description"] + " " + df["requirements"]

X = df["text"]
y = df["fraudulent"]   # 1 = fake, 0 = real

# 3. Split into training and testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Turn text into numbers (TF-IDF)
vectorizer = TfidfVectorizer(stop_words="english", max_features=5000)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# 5. Train the model
model = LogisticRegression(max_iter=1000, class_weight="balanced")
model.fit(X_train_vec, y_train)

# 6. Check how good it is
predictions = model.predict(X_test_vec)
print("Accuracy:", accuracy_score(y_test, predictions))

# 7. Save the model
with open("model.pkl", "wb") as f:
    pickle.dump((vectorizer, model), f)

print("Model saved as model.pkl")