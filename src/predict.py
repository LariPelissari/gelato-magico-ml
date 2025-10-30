import joblib
import os
import numpy as np

model_path = os.path.join(os.path.dirname(__file__), '..', 'modelo_vendas.pkl')
model_path = os.path.normpath(model_path)

def load_model():
    return joblib.load(model_path)

def prever_vendas(temperatura):
    modelo = load_model()
    x = np.array([[temperatura]])
    pred = modelo.predict(x)[0]
    return float(pred)

if __name__ == '__main__':
    for t in [25, 30, 35]:
        p = prever_vendas(t)
        print(f'Temperatura: {t}°C -> Vendas estimadas: {p:.0f} sorvetes')
