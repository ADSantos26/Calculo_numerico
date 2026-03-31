# Simulação de Sedimentação de Esfera - Método Runge-Kutta (RK4)

Este repositório contém a implementação computacional do Programa para Casa #1 (PPC1) da disciplina de Cálculo Numérico Aplicado. O objetivo do código é resolver numericamente a equação diferencial ordinária que descreve a sedimentação de uma esfera em um fluido, utilizando o método de Runge-Kutta de 4ª ordem (RK4), e comparar os resultados com as soluções analíticas exatas.

## Estrutura do Projeto

* `sedimentacao_r4k.py`: Script principal em Python contendo a implementação do método numérico e a geração das análises.
* `requirements.txt`: Lista de dependências e bibliotecas necessárias para executar o código.
* `README.md`: Documentação com instruções de execução.

## Pré-requisitos

Para executar este projeto, você precisará ter o [Python 3.x](https://www.python.org/downloads/) instalado em sua máquina.

## Instruções de Instalação e Execução

Siga o passo a passo abaixo para criar um ambiente virtual, instalar as dependências e rodar a simulação.

### 1. Clone o repositório (Opcional)
Se você ainda não baixou os arquivos, clone este repositório:
```bash
git clone https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git
cd NOME_DO_REPOSITORIO
```

### 2. Crie o Ambiente Virtual (.venv)
É uma boa prática isolar as bibliotecas do projeto usando um ambiente virtual. No terminal, execute:
```bash
python -m venv .venv
```

### 3. Ative o Ambiente Virtual
A ativação depende do seu sistema operacional:

* **Windows:**
	```cmd
	.venv\Scripts\activate
	```
* **Linux ou macOS:**
	```bash
	source .venv/bin/activate
	```
*(Quando ativado, você verá `(.venv)` no início da linha do seu terminal).*

### 4. Instale as Bibliotecas Necessárias
Com o ambiente ativado, instale as dependências listadas no arquivo `requirements.txt` executando:
```bash
pip install -r requirements.txt
```

### 5. Execute o Script
Agora, basta rodar o programa principal:
```bash
python sedimentacao_r4k.py
```

## Resultados Esperados

Ao rodar o script, o programa executará o cálculo numérico e abrirá três janelas interativas com os gráficos referentes às análises solicitadas na atividade:
1. Comparação entre a solução numérica e analítica para o limite assintótico de Stokes ($Re \rightarrow 0$).
2. Análise do erro absoluto em função do passo de tempo ($h$).
3. Comportamento da solução considerando os efeitos inerciais ($Re \neq 0$) e seu desvio em relação ao regime de Stokes.

Além de serem exibidos na tela, os gráficos serão automaticamente salvos na mesma pasta do projeto no formato `.png` (`analise_1_stokes.png`, `analise_2_erros_h.png` e `analise_3_inercial.png`).

## Observação

Substitua `https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git` pelo link real do seu repositório no GitHub.
