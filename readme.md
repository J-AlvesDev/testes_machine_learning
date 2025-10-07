# Previsão de Preços de Pizza com Regressão Linear Simples

Este é um projeto introdutório de Machine Learning desenvolvido com o objetivo de aprender e aplicar os conceitos básicos de Regressão Linear Simples. Ele utiliza um pequeno dataset (em formato CSV) contendo o diâmetro de pizzas e seus respectivos preços, para treinar um modelo capaz de prever o preço com base no diâmetro.
O projeto também inclui uma interface interativa criada com Streamlit para demonstrar o modelo em ação.

# Destaques do Projeto

- Aprendizado Introdutório: Focado na aplicação prática da Regressão Linear Simples.
- Análise de Dados: Utilização do Pandas para carregar e inspecionar o dataset.
- Modelagem de ML: Implementação do modelo com Scikit-learn (sklearn).
- Interface Web: Criação de um dashboard simples com Streamlit para visualização e interação.

# Tecnologias Utilizadas

Python - Linguagem de programação principal.
Pandas - Manipulação e carregamento do dataset (.csv).
Scikit-learn (sklearn) - Framework de Machine Learning (Regressão Linear).
Streamlit - Criação da interface web interativa.
Matplotlib - (Opcional) Usado para visualização dos dados e da linha de regressão.

# Como Rodar o Projeto Localmente

Pré-requisitos

Certifique-se de ter o Python instalado em sua máquina.

1. Clonar o Repositório
2. Criar e Ativar um Ambiente Virtual (Recomendado)
   python -m venv venv

# No Linux/macOS

source venv/bin/activate

# No Windows

.\venv\Scripts\activate

3. Instalar as Dependências
   Crie um arquivo chamado requirements.txt com o seguinte conteúdo:
   pandas
   scikit-learn
   streamlit
   matplotlib

E instale as bibliotecas:
pip install -r requirements.txt

4. Executar o Aplicativo Streamlit
   Navegue até a pasta que contém o script principal (app.py, por exemplo) e execute:
   streamlit run src/app.py

O aplicativo será aberto automaticamente no seu navegador padrão. Você poderá interagir com o slider de diâmetro para ver a previsão de preço feita pelo modelo.

# Dataset (pizzas.csv)

O dataset é intencionalmente simples, contendo apenas duas colunas:
| Diâmetro (cm) | Preço (R$) |

# Contribuição

Contribuições, sugestões e feedback são bem-vindos! Sinta-se à vontade para abrir uma issue ou enviar um pull request.
Licença
