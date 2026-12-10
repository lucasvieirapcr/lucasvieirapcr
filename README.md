<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=3B4DFF&height=190&section=header&text=Lucas%20Vieira&fontSize=44&fontColor=ffffff&fontAlignY=34&desc=Dados%20%7C%20Automa%C3%A7%C3%A3o%20%7C%20IA%20aplicada&descAlignY=56&descColor=E8ECFF" />

### Analista de Dados · Automação & IA · Ciência de Dados

Transformo dados em decisões e processos manuais em automações: análises, modelos, dashboards, fluxos e agentes de IA

[![Portfólio](https://img.shields.io/badge/Portfólio-3B4DFF?style=for-the-badge&logo=vercel&logoColor=white)](https://lucasvieira-dados.vercel.app/)
[![Ciência de Dados](https://img.shields.io/badge/Ciência_de_Dados-1C2A8C?style=for-the-badge&logo=r&logoColor=white)](https://lucasvieira-dados.vercel.app/cientista-de-dados)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucasvieiradf/)
[![Gmail](https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:luc4s.vieir4.g@gmail.com)
![Brasília](https://img.shields.io/badge/Brasília_DF-Presencial_|_Híbrido_|_Remoto-5B6170?style=for-the-badge)

</div>

---

## Sobre mim

Bacharel em **Ciência da Computação** (UDF, 2026), com **mais de 2 anos trabalhando com dados**. Faço análise exploratória, estatística aplicada e modelos preditivos com **R, Python e SQL**, a partir de bancos, APIs e coleta automatizada na web. Também construo **automações e agentes de IA** com **n8n, Power Automate, Python e Node.js**, integrando APIs, planilhas, e-mail, Teams e bancos de dados. Gosto de entregar o resultado pronto para quem decide: relatório em PDF gerado por código, dashboard, API ou um fluxo que roda sozinho.

- 📊 **Hoje:** dados e automação na Alldax Contabilidade (Grupo 3SA): RPA com Python e Power Automate, agentes de IA, análises estatísticas, bases fiscais da Reforma Tributária e painéis em Power BI
- 🦷 **Cofundador da String System:** plataforma de IA e gestão para clínicas odontológicas, com agentes no WhatsApp para atendimento 24/7, triagem, agendamento, lembretes e NPS
- 🧾 **Desenvolvo o Emitte:** plataforma fiscal integrada a mais de 3.300 municípios
- 🏥 **Antes:** analista de dados e automação na GEAP Autogestão em Saúde: automações com n8n, Python e Power Automate entre Databricks, SQL Server e Power Apps, APIs em Flask para web scraping
- 🎯 **Busco:** vagas de **Ciência de Dados** e **Analista de Dados e Automações**

---

## Projetos

### Ciência de dados

| Projeto | Pergunta que responde | Técnicas | Stack |
|---|---|---|---|
| 📄 [**Relatório estatístico automatizado**](https://github.com/lucasvieirapcr/relatorio-sobrevivencia-empresas) | Quantas empresas brasileiras sobrevivem e por quanto tempo? | Curvas de sobrevivência, IC 95%, teste de diferença de proporções, ajuste Weibull | R · knitr · LaTeX · ggplot2 · Docker · cron |
| 🤖 [**Assistente da LC 123/2006**](https://github.com/lucasvieirapcr/assistente-lc123) | O que a lei do Simples Nacional diz sobre a minha dúvida? | RAG, busca híbrida BM25 + semântica, avaliação com perguntas de teste | Python · NLP · LangGraph · FastAPI · Docker |
| 📈 [Sobrevivência das empresas (IBGE)](https://lucasvieira-dados.vercel.app/cientista-de-dados) | Em que setor e porte uma empresa fecha mais cedo? | Análise de sobrevivência, regressão, vida mediana | R · API do SIDRA |
| 🧮 [Previsão de inadimplência](https://lucasvieira-dados.vercel.app/cientista-de-dados) | Quem tem mais risco de não pagar um empréstimo? | EDA, seleção de variáveis, Random Forest, métricas de classificação | Python · Pandas · Scikit-Learn |
| 🧪 [Teste de impacto](https://lucasvieira-dados.vercel.app/cientista-de-dados) | Uma ação mudou mesmo o resultado ou foi acaso? | Teste t de Welch, intervalo de confiança, d de Cohen | Python |
| 🗂️ [Segmentação de clientes](https://lucasvieira-dados.vercel.app/cientista-de-dados) | Que grupos de clientes existem na base? | k-means++, regressão | Python · Scikit-Learn |
| 🛒 [Vendas no marketplace Wish](https://lucasvieira-dados.vercel.app/data-science) | Que fatores fazem um produto vender mais? | Análise exploratória e de correlação | Python · Pandas · Matplotlib · Seaborn |

#### Destaque: relatório que se escreve sozinho

O R lê a API do IBGE, ajusta os modelos e faz os testes; o **knitr** escreve cada número, tabela e gráfico dentro do texto; o **LaTeX** monta o PDF. Um script no cron gera uma versão nova por mês, sem ninguém copiar números à mão.

> Coorte de 2017: **76,2%** das empresas seguem ativas após 1 ano e **37,3%** após 5 anos. Empresas maiores sobrevivem **25 pontos percentuais** a mais (IC 95%: 22,6 a 27,4; p < 0,001).

#### Destaque: assistente com avaliação medida

Respostas sempre com o artigo citado e recusa quando a lei não responde. A avaliação automática compara as buscas: **BM25 60%**, **semântica 95%** e **híbrida 100%** de acerto na recuperação, com **100% de recusas corretas**.

### Automação e IA aplicada

| Projeto | O que faz | Stack |
|---|---|---|
| 📧 [**Assistente de e-mail com IA para Outlook**](https://lucasvieira-dados.vercel.app/ai-automation) | Classifica e prioriza e-mails com um modelo de IA e regras/contatos do CRM, atualizando categoria e importância | n8n · OpenAI · Outlook · Monday |
| 🎯 [**Ofertas diárias para clientes em risco de churn**](https://lucasvieira-dados.vercel.app/ai-automation) | Identifica todo dia os clientes com maior risco de cancelar, gera ofertas personalizadas, envia por e-mail e registra num log central | n8n · Gemini · Google Sheets · Gmail |
| 🔎 [Extrator de esquemas de API](https://lucasvieira-dados.vercel.app/ai-automation) | Descobre APIs públicas em sites, raspa a documentação e consolida os esquemas em arquivo | n8n · Gemini · Google Sheets · JSON |
| 🎬 [Criador automático de vídeos](https://lucasvieira-dados.vercel.app/ai-automation) | A partir de histórias e cenas, gera prompts, imagens, áudios e vídeos via API e registra os resultados | n8n · OpenAI · Hugging Face · JSON2Video |
| 📑 [Processamento de planilhas Excel](https://lucasvieira-dados.vercel.app/ai-automation) | Lê planilhas de várias origens (inclusive por URL), transforma os dados e gera um novo Excel salvo localmente ou na nuvem | n8n · HTTP · Google Drive · OneDrive |
| 🧱 [Consulta Databricks → Teams](https://lucasvieira-dados.vercel.app/ai-automation) | Executa uma query no Databricks e envia os resultados para o Teams | Power Automate · Databricks · Teams |
| 📸 [Capturas de tela por e-mail](https://lucasvieira-dados.vercel.app/ai-automation) | Gera capturas (simples e página inteira) de um site, guarda no Dropbox e envia por e-mail | n8n · uProc · Dropbox · AWS SES |
| 📋 [CRUD no Google Sheets](https://lucasvieira-dados.vercel.app/ai-automation) | Insere, busca, atualiza e confere registros em planilhas de forma automática | n8n · Google Sheets |

### Web scraping e integração de dados

| Projeto | O que faz | Stack |
|---|---|---|
| 🕷️ [**Extração diária de painel do Power BI**](https://lucasvieira-dados.vercel.app/web-scraping) | Extrai todo dia os dados de um painel publicado, trata, monta uma mensagem-resumo e envia pelo Teams | Power Automate · Power BI · Teams |
| 🔌 APIs de coleta e integração (GEAP) | APIs RESTful para web scraping e integração entre Databricks, SQL Server e Power Apps | Python · Flask · Selenium · SQL Server |

### Dashboards em Power BI

| Dashboard | Para que serve | Stack |
|---|---|---|
| 💰 [Financeiro](https://lucasvieira-dados.vercel.app/powerbi) | Visão financeira com foco em storytelling e organização visual | Power BI · DAX |
| 📈 [Comercial](https://lucasvieira-dados.vercel.app/powerbi) | Metas por mês, desempenho da equipe de vendas e dos produtos | Power BI · DAX |
| 🧾 [DRE](https://lucasvieira-dados.vercel.app/powerbi) | Demonstrativo de resultado para achar onde otimizar recursos | Power BI · DAX · SQL Server |

---

## Tecnologias

**Linguagens e análise**<br>
![R](https://img.shields.io/badge/R-276DC3?style=for-the-badge&logo=r&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=postgresql&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

**Estatística e machine learning**<br>
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)

**Relatórios e visualização**<br>
![LaTeX](https://img.shields.io/badge/LaTeX-008080?style=for-the-badge&logo=latex&logoColor=white)
![knitr](https://img.shields.io/badge/knitr-276DC3?style=for-the-badge&logo=r&logoColor=white)
![ggplot2](https://img.shields.io/badge/ggplot2-276DC3?style=for-the-badge&logo=r&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Looker Studio](https://img.shields.io/badge/Looker_Studio-4285F4?style=for-the-badge&logo=looker&logoColor=white)

**Dados e bancos**<br>
![SQL Server](https://img.shields.io/badge/SQL_Server-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Databricks](https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)

**Automação e integrações**<br>
![n8n](https://img.shields.io/badge/n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white)
![Power Automate](https://img.shields.io/badge/Power_Automate-0066FF?style=for-the-badge&logo=powerautomate&logoColor=white)
![Microsoft 365](https://img.shields.io/badge/Microsoft_365-D83B01?style=for-the-badge&logo=microsoft&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-43B02A?style=for-the-badge&logo=selenium&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![APIs REST](https://img.shields.io/badge/APIs_REST-5B6170?style=for-the-badge&logoColor=white)

**IA generativa e NLP**<br>
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)
![WhatsApp](https://img.shields.io/badge/Agentes_no_WhatsApp-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)
![LLMs](https://img.shields.io/badge/LLMs-3B4DFF?style=for-the-badge&logoColor=white)
![RAG](https://img.shields.io/badge/RAG_e_busca_híbrida-5B6170?style=for-the-badge&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)

**Ambiente**<br>
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Linux](https://img.shields.io/badge/Linux_·_Bash_·_cron-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)

---

## Como eu trabalho

1. **Começo pela pergunta de negócio**, não pelo modelo
2. **Conheço os dados antes de modelar**: análise exploratória, qualidade e vieses
3. **Escolho o método mais simples que responde bem** e mostro a incerteza (intervalos, testes, métricas)
4. **Automatizo o que se repete**: o relatório do mês seguinte sai sozinho e o processo manual vira um fluxo que roda sem ninguém
5. **Explico o resultado em linguagem de gestor**, com o número que importa em destaque

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=3B4DFF&height=110&section=footer" />

*Aberto a oportunidades em **Análise de Dados**, **Automação & IA** e **Ciência de Dados**: Brasília, híbrido ou remoto*

</div>
