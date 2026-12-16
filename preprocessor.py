from sklearn.preprocessing import StandardScaler

class Preprocessor:
    def __init__(self):
        self.scaler = StandardScaler()
        self.medians = {}
        self.is_fitted = False

    def fit(self, X):
        X = X.copy()

        self.medians['Age'] = X['Age'].median()
        self.medians['Fare'] = X['Fare'].median()

        X['Age'] = X['Age'].fillna(self.medians['Age'])
        X['Fare'] = X['Fare'].fillna(self.medians['Fare'])

        X['FamilySize'] = X['SibSp'] + X['Parch'] + 1

        self.scaler.fit(
            X[['Age', 'Fare', 'FamilySize']]
        )

        self.is_fitted = True

    def transform(self, X):
        if not self.is_fitted:
            raise ValueError("Preprocessor has not been fitted.")

        X = X.copy()

        X['Age'] = X['Age'].fillna(self.medians['Age'])
        X['Fare'] = X['Fare'].fillna(self.medians['Fare'])

        X['FamilySize'] = X['SibSp'] + X['Parch'] + 1

        X[['Age', 'Fare', 'FamilySize']] = self.scaler.transform(
            X[['Age', 'Fare', 'FamilySize']]
        )

        X['Sex'] = X['Sex'].map({'male': 0, 'female': 1})

        return X[['Pclass', 'Sex', 'Age', 'Fare', 'FamilySize']]

