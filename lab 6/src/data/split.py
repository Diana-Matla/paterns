from sklearn.model_selection import train_test_split


def split_data(X, y, validation_size, test_size, random_state):
    holdout = validation_size + test_size
    X_train, X_tmp, y_train, y_tmp = train_test_split(
        X, y, test_size=round(holdout, 2), random_state=random_state
    )
    X_val, X_test, y_val, y_test = train_test_split(
        X_tmp, y_tmp, test_size=test_size / holdout, random_state=random_state
    )
    return (X_train, y_train), (X_val, y_val), (X_test, y_test)
