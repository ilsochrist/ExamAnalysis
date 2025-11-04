# 🩺 De PDFs a Insights: Análise Automatizada de Exames Médicos com Azure AI

## 🌟 Visão Geral do Projeto

Este projeto pessoal de Health Tech demonstra a construção de um pipeline automatizado para extração, estruturação e análise de dados históricos de exames médicos (fictícios) armazenados em formato **PDF**.

O objetivo principal foi quebrar os "silos de dados" contidos em documentos estáticos, utilizando **Inteligência Artificial (IA) da Azure** para transformar informações vitais em *insights* acionáveis para o cuidado ao paciente.

## 💡 Stack Tecnológico (Microsoft Azure Cloud)

| Categoria | Serviço Azure | Uso no Projeto |
| :--- | :--- | :--- |
| **Data Lake/Storage** | Azure Blob Storage | Repositório central seguro para PDFs brutos e o arquivo CSV estruturado final. |
| **Extração Inteligente (IA)** | Azure Document Intelligence | Serviço de IA treinado para ler, identificar e extrair dados-chave de exames médicos via URLs SAS. |
| **Segurança/Acesso** | URLs SAS (*Shared Access Signatures*) | Garantia de acesso seguro e temporário aos PDFs no Blob Storage para o serviço de IA. |
| **Output** | CSV Padronizado | Arquivo final (`resultados_exames.csv`) contendo os dados estruturados. |
| **Visualização/BI** | Power BI | Criação de *dashboards* dinâmicos para análise histórica e consolidada da jornada de saúde. |
| **Domínio** | Health Tech / Análise Preditiva | Aplicação prática para otimizar a gestão de dados médicos. |

## ⚙️ Fluxo de Trabalho do Pipeline (De Documento a Insight)

O pipeline foi projetado para transformar PDFs brutos em dados prontos para análise de forma escalável:

1.  **Centralização:** PDFs de exames são depositados no container inicial do **Azure Blob Storage**.
2.  **Autenticação Segura:** Geração de **URLs SAS** para permitir que o serviço de IA acesse os arquivos com segurança e isolamento.
3.  **Extração com IA:** O **Azure Document Intelligence** lê o conteúdo (nome do paciente, datas, tipo de exame, métricas e resultados) de cada PDF.
4.  **Estruturação:** Os dados extraídos são consolidados e padronizados em um formato tabular.
5.  **Persistência:** O arquivo estruturado (`resultados_exames.csv`) é depositado em um container de consumo final no Blob Storage.
6.  **Consumo:** O **Power BI** se conecta ao CSV estruturado para gerar *insights* históricos e consolidados.

## 🎯 Resultado e Valor de Negócio (Health Tech)

Este projeto alcançou a automatização de um processo que era tipicamente manual e demorado:

* **Otimização:** Transformou o tempo gasto em gestão de documentos em tempo dedicado à análise de dados.
* **Insights Históricos:** Permitiu a consolidação de anos de dados de saúde em um único painel, algo impossível com PDFs isolados.
* **Potencial Preditivo:** A estruturação dos dados abre um caminho imediato para a aplicação de modelos de análise preditiva, promovendo um **cuidado ao paciente proativo e baseado em dados**.

Este é um exemplo claro de como a **Cloud, IA e BI** podem revolucionar a gestão de dados na área da saúde.

---
