import pandas as pd

df_base = pd.read_csv("data/whatsapp_intent_train.csv")
df_spam = pd.read_csv("data/whatsapp_intent_sms_spam.csv")
df_qualified = pd.read_csv("data/whatsapp_intent_qualified.csv")

df = pd.concat([df_base, df_spam, df_qualified], ignore_index=True)
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

print(df["label"].value_counts())

df.to_csv("data/whatsapp_intent_final.csv", index=False)
print("✅ Final dataset saved")
