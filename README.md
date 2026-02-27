# Análise Comparativa de Eficiência e Desempenho: Motores de Indução vs. PMSM em Aplicações de Veículos Elétricos

Este repositório contém uma análise comparativa detalhada entre motores de indução (IM) e motores síncronos de ímã permanente (PMSM) para aplicações em veículos elétricos (EVs). O estudo aborda princípios de funcionamento, modelagem matemática, simulações de desempenho e eficiência, e análise térmica, culminando em um relatório técnico completo.

## 🎯 Objetivo da Pesquisa

Analisar o funcionamento do sistema de tração de veículos elétricos, modelar matematicamente seu desempenho energético e simular cenários de operação para avaliar a eficiência e o consumo, com foco na comparação entre motores IM e PMSM.

## 🧱 Estrutura do Repositório

```
ev-traction-system-analysis/
│
├── README.md
├── data/
│   └── simulation_results.csv
├── notebooks/
│   └── traction_simulation.py
├── report/
│   └── Technical_Report.md
└── images/
    └── simulation_plots.png
```

## 📖 Conteúdo

*   **`README.md`**: Este arquivo, fornecendo uma visão geral do projeto.
*   **`data/simulation_results.csv`**: Resultados numéricos das simulações de consumo de energia.
*   **`notebooks/traction_simulation.py`**: Script Python utilizado para as simulações de eficiência, consumo e análise térmica.
*   **`report/Technical_Report.md`**: O relatório técnico completo, detalhando a metodologia, resultados e conclusões da análise.
*   **`images/simulation_plots.png`**: Gráficos gerados a partir das simulações, ilustrando os mapas de eficiência, consumo de energia e aumento de temperatura.

## 📈 Ferramentas Utilizadas

As simulações foram desenvolvidas em Python, utilizando as seguintes bibliotecas:

*   **NumPy**: Para operações numéricas e cálculos matemáticos.
*   **Pandas**: Para manipulação e análise de dados.
*   **Matplotlib**: Para a geração dos gráficos e visualização dos resultados.

## 🚀 Como Utilizar

1.  **Clonar o Repositório**:
    ```bash
    git clone https://github.com/seu-usuario/ev-traction-system-analysis.git
    cd ev-traction-system-analysis
    ```
2.  **Instalar Dependências**:
    ```bash
    pip install numpy pandas matplotlib
    ```
3.  **Executar as Simulações**:
    O script `traction_simulation.py` pode ser executado para gerar os dados e gráficos. Os resultados serão salvos nas pastas `data/` e `images/`.
    ```bash
    python notebooks/traction_simulation.py
    ```
4.  **Visualizar o Relatório**:
    O relatório técnico (`report/Technical_Report.md`) pode ser visualizado diretamente em qualquer editor de Markdown ou no GitHub.

## 📝 Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests para melhorias, correções ou novas análises.
