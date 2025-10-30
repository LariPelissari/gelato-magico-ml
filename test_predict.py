from src.predict import prever_vendas
if __name__ == '__main__':
    print('Teste rápido de previsões:')
    for t in [20, 28, 36]:
        p = prever_vendas(t)
        print(f'{t}C -> {p:.0f}')
