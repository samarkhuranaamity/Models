from sklearn.linear_model import LogisticRegression

def create_model():
    return LogisticRegression(
        multi_class="multinomial",
        max_iter=1000
    )
