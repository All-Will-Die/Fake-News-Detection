# %%
from sklearn.model_selection import train_test_split
import spacy
from sklearn.feature_extraction.text import CountVectorizer
import pandas as pd

# %%
df1 = pd.read_csv("Fake.csv")
df2 = pd.read_csv("True.csv")

# %%
df1["Real/Fake"] = 1
df2["Real/Fake"] = 0

# %%
df = pd.concat((df1,df2), axis = 0)

# %%
df.drop("title",axis = 1 ,inplace = True)
df.drop("subject",axis = 1 ,inplace = True)
df.drop("date",axis = 1 ,inplace = True)

# %%
nlp = spacy.load("en_core_web_sm")
def preprocess(text):
    functional_token = []
    doc = nlp(text)
    for token in doc:
        if token.lemma_ or token.is_punct:
            continue
        else:
            functional_text.append(str(token))
    return " ".join(functional_token)            

# %%
v = CountVectorizer(ngram_range = (1,2))
x = v.fit_transform(df["text"])

# %%
x_train , x_test , y_train , y_test = train_test_split(x,df["Real/Fake"], test_size = 0.2, random_state = 1015)

# %%
from sklearn.linear_model import LogisticRegression
model = LogisticRegression()
model.fit(x,df["Real/Fake"])


# %%
model.score(x_test,y_test)

# %%
model.predict(x_test)

# %%
def Transform(text):
    b = v.transform([str(text)])
    y_pred = model.predict(b)
    if y_pred == 0:
        print("News is True!!")

    else:
        print("Fake News!!")

# %%
a = input("Enter your News: ")
Transform(a)

# %%


# %%



