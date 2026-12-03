# Canvas do Projeto — PhishGuard

## 1. Definição do problema
Sites de phishing imitam páginas legítimas para enganar pessoas e obter dados pessoais ou financeiros. O projeto investiga como características estruturadas de páginas web podem ser usadas para classificar registros como phishing ou legítimos.

## 2. Justificativa
A identificação de páginas fraudulentas é uma aplicação prática de segurança da informação. Um classificador pode ajudar a reconhecer padrões presentes em exemplos históricos e servir como recurso educativo para demonstrar Machine Learning aplicado à cibersegurança.

## 3. Objetivo geral
Desenvolver e avaliar um modelo de Machine Learning para classificar registros de sites como potencialmente fraudulentos ou legítimos.

## 4. Objetivos específicos
- Utilizar uma base pública de phishing.
- Inspecionar e preparar as características.
- Treinar um algoritmo supervisionado.
- Avaliar o modelo com métricas de classificação.
- Criar uma interface demonstrativa para receber características e mostrar a classe prevista.

## 5. Coleta de dados
Foi escolhida a base **Phishing Websites (UCI Dataset 327)**, disponível no UCI Machine Learning Repository:
https://archive.ics.uci.edu/dataset/327/phishing+websites

A cópia usada no notebook contém 11.055 registros e 31 colunas: 30 características e a coluna-alvo `Result`.

## 6. Preparação dos dados
- Arquivo utilizado: `Training Dataset.arff`.
- Leitura do arquivo ARFF com `scipy.io.arff`.
- Conversão dos dados para DataFrame com Pandas.
- Conversão de valores binários de texto, quando necessário.
- Coluna-alvo: `Result`.
- Valores ausentes observados: zero.
- Codificação usada na avaliação: `-1` para phishing e `1` para legítimo.

## 7. Análise exploratória
Distribuição observada na base:
- Legítimos (`1`): 6.157 registros.
- Phishing (`-1`): 4.898 registros.

A base contém 11.055 linhas e 31 colunas.

## 8. Modelagem
- Tipo: aprendizado supervisionado, classificação binária.
- Algoritmo: Random Forest Classifier.
- Parâmetros informados: `n_estimators=100`, `random_state=42`.
- Divisão: 80% treino e 20% teste.
- Estratificação: `stratify=y`.

## 9. Avaliação
Resultados observados no conjunto de teste de 2.211 registros:
- Acurácia: 97,42%.
- Phishing: precisão 0,98; recall 0,96; F1-score 0,97 (980 exemplos).
- Legítimo: precisão 0,97; recall 0,98; F1-score 0,98 (1.231 exemplos).

Matriz de confusão (linhas = classe real; colunas = prevista; ordem `-1, 1`):

| | Previsto phishing | Previsto legítimo |
|---|---:|---:|
| Real phishing | 942 | 38 |
| Real legítimo | 19 | 1.212 |

## 10. Aplicativo demonstrativo
A interface é construída com Streamlit. O usuário seleciona valores para as 30 características esperadas pelo modelo; o aplicativo monta um registro e exibe a classe prevista.

**Limitação:** a versão atual não recebe uma URL e não visita sites. Ela classifica características preenchidas no formulário. Portanto, deve ser apresentada como protótipo acadêmico de classificação, não como scanner de links em tempo real.

## 11. Entregáveis
- Notebook Google Colab com preparação, treinamento e avaliação.
- Código do aplicativo em `app.py`.
- Artefatos do modelo: `phishguard_model.pkl` e `phishguard_features.pkl`.
- Dependências em `requirements.txt`.
- Repositório GitHub com código e documentação.
- Slides e vídeo de demonstração a serem finalizados.

## 12. Riscos e limitações
- O desempenho medido depende da base e da divisão treino/teste utilizadas.
- Acurácia não significa que todas as previsões individuais estarão corretas.
- O protótipo não substitui ferramentas profissionais de segurança.
- Os arquivos serializados do modelo devem ser executados em ambiente com versões compatíveis das bibliotecas Python utilizadas no treinamento.
