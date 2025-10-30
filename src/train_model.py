import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib
import mlflow
import mlflow.sklearn
import os

def main():
    # caminhos
    data_path = os.path.join(os.path.dirname(__file__), '..', 'inputs', 'dados_vendas.csv')
    data_path = os.path.normpath(data_path)
    df = pd.read_csv(data_path)

    X = df[['temperatura']]
    y = df['vendas']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    mlflow.set_experiment('previsao_vendas_sorvete')

    with mlflow.start_run():
        model = LinearRegression()
        model.fit(X_train, y_train)

        preds = model.predict(X_test)

        mae = mean_absolute_error(y_test, preds)
        r2 = r2_score(y_test, preds)

        mlflow.log_metric('MAE', mae)
        mlflow.log_metric('R2', r2)

        mlflow.sklearn.log_model(model, 'modelo_vendas')
        model_path = os.path.join(os.path.dirname(__file__), '..', 'modelo_vendas.pkl')
        joblib.dump(model, model_path)

        print(f'MAE: {mae:.2f}')
        print(f'R2: {r2:.2f}')
        print(f'Modelo salvo em: {model_path}')

if __name__ == '__main__':
    main()
