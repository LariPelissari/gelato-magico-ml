# 🍦 Gelato Mágico - Previsão de Vendas de Sorvete

Projeto de exemplo para treinar e servir um **modelo de regressão** que prevê vendas de sorvete a partir da temperatura.

![Azure](https://img.shields.io/badge/Azure-0078D4?style=flat-square&logo=microsoft-azure&logoColor=white)	
![Microsoft](https://img.shields.io/badge/Microsoft-000000?style=flat-square&logo=microsoft&logoColor=white)	
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.x-blue.svg?style=flat-square&logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-orange.svg?style=flat-square&logo=scikit-learn&logoColor=white)
![MLflow](https://img.shields.io/badge/MLflow-darkgreen.svg?style=flat-square&logo=mlflow&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B.svg?style=flat-square&logo=streamlit&logoColor=white)
---

## ⚙️ Tecnologias Utilizadas

Este projeto foi construído utilizando as seguintes ferramentas do ecossistema da Azure (Microsoft) e MLOps:

* **Python 3.x**
* **Pandas** e **NumPy**: Para manipulação e análise eficiente dos dados de entrada.
* **Scikit-learn**: O *motor* para o treinamento do modelo de Regressão Linear.
* **MLflow**: Essencial para o rastreamento de experimentos, métricas e o **versionamento** do modelo treinado.
* **Streamlit**: Utilizado para criar a interface web (`app.py`), permitindo que qualquer pessoa faça previsões de forma intuitiva.
* **Joblib**: Usado para a serialização e carregamento rápido do modelo treinado (`modelo_vendas.pkl`).
---

## Estrutura do repositório

```
gelato-magico-ml/
├── inputs/
│   └── dados_vendas.csv
├── src/
│   ├── train_model.py
│   └── predict.py
├── app.py               # Streamlit app
├── requirements.txt
├── README.md
└── images/
    └── plot_relation.png
```

## 🚀 Como Executar o Projeto

### 1. Clonar o repositório
```bash
git clone https://github.com/LariPelissari/gelato-magico-ml.git
cd gelato-magico-ml

```

### 2. Crie um ambiente virtual e instale dependências:
```bash
python -m venv venv
source venv/bin/activate  # mac/linux
venv\Scripts\activate   # windows
pip install -r requirements.txt
```

### 3. Treine o modelo:
```bash
python src/train_model.py       
```
- Este passo treina o modelo de Regressão Linear usando o scikit-learn, registra as métricas no MLflow e salva o modelo serializado como modelo_vendas.pkl


### 4. Rode o app Streamlit: 
```bash
streamlit run app.py  
```
- Abra o link exibido no terminal (geralmente http://localhost:8501) para acessar o painel web do Gelato Mágico.


### 5. Teste Rápido de Previsão:
```bash
python test_predict.py
```

## Arquivo de dados:
`inputs/dados_vendas.csv` contém dados simulados de temperatura e vendas.

## Notas
- O projeto usa um modelo LinearRegression simples para fins educacionais.
- Para versionamento de modelos com MLflow, inicie o servidor do MLflow se quiser uma UI local:
```bash
mlflow ui
```

## 👩‍💻 Autoria

Projeto desenvolvido por Larissa Pelissari como parte do desafio
“Treinando Seu Primeiro Modelo de Machine Learning para Prever Vendas” da DIO.

Inspirado na sorveteria fictícia Gelato Mágico, aplicando aprendizado de máquina de forma prática e intuitiva. ✨

### 📜 Licença

Este projeto é de uso livre para fins educacionais e de portfólio.
