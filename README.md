# PhishGuard

Sistema acadêmico de apoio à identificação de sites potencialmente fraudulentos usando Machine Learning.

## Integrantes

- Gedeão Lins Fernandes
- Verônica

## Acesso ao projeto

- **Aplicativo publicado:** https://phishguard-uk6ncqowgwfqhrbxmcfhtm.streamlit.app/
- **Notebook Google Colab:** https://colab.research.google.com/drive/1sdadQXu5FFkkP8p9TxcY7Gw00kjbP37M?usp=sharing
- **Vídeo demonstrativo:** https://drive.google.com/file/d/1x7cyzT5SH5991j4X6mliJyXpvbWkdESH/view?usp=sharing
- **Canvas do projeto:** [CANVAS.md](CANVAS.md)

## Objetivo

Treinar um classificador para reconhecer padrões associados a sites de phishing a partir de características estruturadas de páginas web.

## Base de dados

- **Fonte:** UCI Machine Learning Repository — [Phishing Websites (Dataset 327)](https://archive.ics.uci.edu/dataset/327/phishing+websites)
- **Registros:** 11.055
- **Características de entrada:** 30
- **Alvo:** `Result` (`-1` = phishing; `1` = legítimo, conforme a codificação usada neste projeto)
- **Valores ausentes observados:** 0

## Modelo e avaliação

Foi utilizado um `RandomForestClassifier` com 100 árvores (`n_estimators=100`) e `random_state=42`. A divisão informada no notebook foi de 80% para treino e 20% para teste, com estratificação.

Resultados observados no conjunto de teste (2.211 registros):

- **Acurácia:** 97,42%
- **Phishing (-1):** precisão 0,98; recall 0,96; F1-score 0,97; suporte 980.
- **Legítimo (1):** precisão 0,97; recall 0,98; F1-score 0,98; suporte 1.231.
- **Matriz de confusão** (linhas = classe real; colunas = classe prevista; ordem das classes: -1, 1):

  | | Previsto phishing | Previsto legítimo |
  |---|---:|---:|
  | Real phishing | 942 | 38 |
  | Real legítimo | 19 | 1.212 |

## Executar localmente

1. Clone ou baixe este repositório.
2. Coloque os arquivos `phishguard_model.pkl` e `phishguard_features.pkl` na mesma pasta de `app.py`.
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Inicie o aplicativo:
   ```bash
   streamlit run app.py
   ```

## Limitação importante do protótipo

O aplicativo atual recebe as 30 características da base por meio de um formulário. **Ele não recebe uma URL nem visita ou verifica sites diretamente.** A classificação é uma demonstração acadêmica com características fornecidas pelo usuário.

O resultado do modelo não é garantia de segurança. Não use este protótipo como única proteção para acessar sites ou inserir dados pessoais.

## Estrutura

```
PhishGuard/
├── app.py
├── phishguard_model.pkl
├── phishguard_features.pkl
├── requirements.txt
├── README.md
└── CANVAS.md
```

## Autorias

Projeto acadêmico desenvolvido por Gedeão Lins Fernandes e Verônica.
