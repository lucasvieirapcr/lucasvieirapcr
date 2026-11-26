<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=1A3A5C&height=200&section=header&text=Lucas%20Vieira&fontSize=44&fontColor=ffffff&fontAlignY=36&desc=Dados%20%7C%20Automa%C3%A7%C3%A3o%20%7C%20Integra%C3%A7%C3%B5es%20%7C%20IA&descAlignY=58&descColor=7ecef4" />

# Olá! Eu transformo processos manuais em fluxos de dados automatizados 👋

**Analista de Dados e Automação** com experiência em produção: integrações entre sistemas, pipelines, dashboards e agentes de IA que rodam todos os dias resolvendo problemas reais de negócio.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucasvieiradf/)
[![Gmail](https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:luc4s.vieir4.g@gmail.com)
![Brasília](https://img.shields.io/badge/Brasília_DF-Híbrido_|_Remoto-1A3A5C?style=for-the-badge)

</div>

---

## 🧭 Sobre mim

Comecei resolvendo problemas do dia a dia com planilhas e automações, e descobri que o que mais gosto é **fazer os dados fluírem sozinhos**: sair de um sistema, passar por regras de negócio, chegar limpos em outro lugar e virar decisão.

Hoje trabalho com **Python, SQL, APIs, n8n e Power BI**, construo **agentes de IA** usados em atendimento real e atuo em um **projeto tributário** ligado à Reforma Tributária, com regras fiscais, NCM e grandes volumes de dados.

Também desenvolvo em **Java com Spring Boot**, o que me dá base sólida em APIs REST, segurança e boas práticas de engenharia de software.

> 🎯 **Busco oportunidades em:** Automação de Dados · Engenharia de Dados · Integrações · IA aplicada

---

## 🏭 Em produção, de verdade

Antes dos projetos de portfólio, o que já roda no mundo real:

| Onde | O que eu construí | Stack |
|---|---|---|
| **Projeto tributário** | Estruturação de dados fiscais (NCM, CEST, ST) e apoio à adequação à Reforma Tributária (IBS/CBS) | Python · SQL · Excel |
| **Clínicas (String System)** | Agentes de IA que atendem e agendam pacientes, integrados aos sistemas da clínica | n8n · LLMs · APIs · Supabase |
| **Automações** | +15 automações eliminando tarefas manuais e integrando sistemas via API e webhooks | n8n · Power Automate · Python |
| **BI e monitoramento** | +10 dashboards para decisão de negócio e monitoramento de infraestrutura | Power BI · Grafana · Zabbix |

<sub>*Detalhes de clientes e dados internos são confidenciais; os projetos abaixo mostram as mesmas técnicas com dados públicos ou sintéticos.*</sub>

---

## 🚀 Projeto em Destaque — Hub de Integração

> **A espinha dorsal de dados de uma empresa**, construída do zero: integra ERP em Oracle, APIs REST, webhooks e arquivos legados, com ELT em camadas, PL/SQL, Airflow, observabilidade e base pronta para IA.

```
📌 O problema: sistemas que não conversam, relatórios montados à mão e cargas lentas.
📌 A solução: integrações idempotentes, pipelines orquestrados e rotinas analíticas automáticas.
📌 O resultado: medido antes e depois, com cada gargalo documentado.
```

| Capacidade | Como foi feito |
|---|---|
| Integração com APIs REST | Python · paginação · retry com backoff · limite de requisições |
| Webhooks confiáveis | FastAPI · assinatura HMAC · inbox idempotente · dead letter queue |
| Arquivos legados | SFTP · validação · quarentena de linhas inválidas |
| ETL/ELT em camadas | raw → stg → dw · cargas incrementais · `MERGE` |
| Regras no banco | PL/SQL · `BULK COLLECT` / `FORALL` · testes com utPLSQL |
| Orquestração | Apache Airflow · dependências · backfill · SLA |
| Otimização | Planos de execução · particionamento · benchmark antes × depois |
| Observabilidade | Prometheus · Grafana · alertas · qualidade de dados |
| Governança | Linhagem da origem ao relatório · auditoria de erros |
| Base para IA | Camada curada · dicionário de dados · busca vetorial no Oracle 23ai |

🟡 **Em construção** — acompanhe a evolução semana a semana no [LinkedIn](https://www.linkedin.com/in/lucasvieiradf/).
🔗 [Ver repositório »](https://github.com/SEU-USUARIO/hub-de-integracao)

---

## 📂 Projetos

**Legenda:** 🟢 concluído · 🟡 em construção · ⚪ próximo da fila

### 🔄 Dados, Automação e Integração

| Projeto | O que resolve | Stack | Status |
|---|---|---|---|
| [Hub de Integração](https://github.com/SEU-USUARIO/hub-de-integracao) | Integra ERP, APIs, webhooks e arquivos com ELT, PL/SQL e observabilidade | Python · Oracle · Airflow · Docker | 🟡 |
| Time de Dados em uma Caixa | Plataforma de dados completa: ingestão, dbt, camada semântica e analista de IA | Python · dbt · DuckDB · Prefect | ⚪ |

### 🤖 IA Aplicada

| Projeto | O que resolve | Stack | Status |
|---|---|---|---|
| Assistente de Normativos | RAG com LLMs open source locais sobre regulação pública, com citações verificadas e auditoria | Python · Ollama · pgvector | ⚪ |

### ☕ Back-End Java

| Projeto | O que resolve | Stack | Status |
|---|---|---|---|
| [SEA — Gestão de Clientes](https://github.com/SEU-USUARIO/sea-clientes-backend) | API REST com JWT, perfis de acesso, validação de CPF e integração ViaCEP | Java · Spring Boot · Spring Security · JPA | 🟢 |

<details>
<summary><b>🔎 Detalhes do SEA — Gestão de Clientes</b></summary>
<br>

| Funcionalidade | Tecnologia |
|---|---|
| API REST com CRUD completo | Spring Boot + Spring Web |
| Autenticação com token JWT | Spring Security + jjwt |
| Controle de permissões por perfil | Spring Security (ADMIN / PADRÃO) |
| Validação de dados (CPF, e-mail, CEP) | Bean Validation |
| Persistência | Spring Data JPA + Hibernate · H2 (dev) / MySQL (prod) |
| Integração com API externa | ViaCEP via RestTemplate |
| Tratamento centralizado de erros | `@RestControllerAdvice` |

- ✅ Validação do algoritmo oficial de CPF
- ✅ Dados sensíveis armazenados com segurança e exibidos mascarados
- ✅ Controle de acesso por papel: admin gerencia, padrão visualiza
- ✅ Exclusão em cascata de telefones e e-mails vinculados
- ✅ CORS configurado para integração com front-end

</details>

---

## 🛠️ Stack & Ferramentas

### 🐍 Dados & Automação (foco atual)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=databricks&logoColor=white)
![n8n](https://img.shields.io/badge/n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white)
![Power Automate](https://img.shields.io/badge/Power_Automate-0066FF?style=for-the-badge&logo=microsoft-power-automate&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Apache Airflow](https://img.shields.io/badge/Airflow-017CEE?style=for-the-badge&logo=apacheairflow&logoColor=white)

### 🗄️ Bancos de Dados & Cloud
![Oracle](https://img.shields.io/badge/Oracle_|_PL%2FSQL-F80000?style=for-the-badge&logo=oracle&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL_Server-CC2927?style=for-the-badge&logo=microsoft-sql-server&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-3FCF8E?style=for-the-badge&logo=supabase&logoColor=white)
![Databricks](https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazon-aws&logoColor=white)

### 🤖 IA
![LLMs](https://img.shields.io/badge/LLMs_&_Agentes-1A3A5C?style=for-the-badge&logo=openai&logoColor=white)
![RAG](https://img.shields.io/badge/RAG-7ecef4?style=for-the-badge&logoColor=black)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white)

### 📊 BI & Observabilidade
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=power-bi&logoColor=black)
![Grafana](https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white)
![Zabbix](https://img.shields.io/badge/Zabbix-D40000?style=for-the-badge&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)

### 🧰 Engenharia
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=github-actions&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=for-the-badge&logo=spring-boot&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)

---

## ⚙️ Como eu trabalho

```python
# Meu pipeline de carreira, orquestrado diariamente 🗓️

entender_o_problema   = Task("Mapear o processo antes de escrever código")
automatizar           = Task("Integrar sistemas via APIs, webhooks e arquivos")
garantir_qualidade    = Task("Testes, idempotência e dados que batem com a origem")
observar              = Task("Logs, métricas e alertas antes do usuário perceber")
documentar            = Task("README, decisões registradas e runbook")
gerar_valor           = Task("Horas economizadas e decisões melhores para o negócio")

(
    entender_o_problema
    >> automatizar
    >> garantir_qualidade
    >> observar
    >> documentar
    >> gerar_valor
)
```

**Princípios que levo para todo projeto:**
- 🔁 **Idempotência** — rodar duas vezes nunca pode duplicar ou quebrar nada
- 👀 **Observabilidade** — se não dá para medir, não dá para confiar
- 🧾 **Rastreabilidade** — todo número tem que poder ser explicado até a origem
- 🛡️ **Dados sensíveis protegidos** — LGPD desde o desenho, não como remendo
- 📏 **Resultado medido** — antes e depois, em números

---

## 🧠 Roadmap de estudos

| ✅ No dia a dia | 📚 Estudando agora | 🔜 Próximos passos |
|---|---|---|
| Python para dados e APIs | Oracle e PL/SQL | dbt e camada semântica |
| SQL (SQL Server, MySQL) | Apache Airflow | Kafka e streaming |
| n8n e Power Automate | Docker | Cloud (Oracle Cloud / AWS) |
| Power BI | Testes de dados e de código | MLOps |
| Agentes de IA e RAG | Observabilidade com Prometheus | Avaliação de LLMs |
| Java + Spring Boot | | |

---

## 📈 GitHub Stats

<div align="center">

<img height="160" src="https://github-readme-stats.vercel.app/api?username=SEU-USUARIO&show_icons=true&theme=tokyonight&include_all_commits=true&count_private=true&hide_border=true" />
<img height="160" src="https://github-readme-stats.vercel.app/api/top-langs/?username=SEU-USUARIO&layout=compact&langs_count=8&theme=tokyonight&hide_border=true" />

</div>

---

## 💡 Por que conversar comigo

- **Já entreguei em produção** — automações, dashboards e agentes de IA usados por pessoas reais todos os dias
- **Entendo o negócio** — fiscal, saúde e atendimento me ensinaram a traduzir regras complexas em sistemas
- **Construo do começo ao fim** — da extração na fonte ao relatório na mão de quem decide
- **Comunico bem** — documentação clara e dashboards que qualquer gestor entende

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=1A3A5C&height=120&section=footer&fontColor=ffffff" />

*Aberto a oportunidades em **Automação de Dados, Engenharia de Dados, Integrações e IA aplicada** — Brasília / Híbrido / Remoto*

</div>
