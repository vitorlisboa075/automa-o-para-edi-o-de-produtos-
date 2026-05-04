# 🚀 Automação de Produtos com Selenium

Este projeto consiste em uma automação desenvolvida em **Python** utilizando **Selenium**, com o objetivo de otimizar processos repetitivos de gestão de produtos em um sistema web.

## 📌 Sobre o projeto

A automação foi criada como uma solução prática aplicada no ambiente de trabalho, com foco em:

* Reduzir tarefas manuais
* Aumentar a produtividade
* Minimizar erros humanos
* Padronizar alterações em produtos

O script percorre uma sequência de códigos de produtos, realiza buscas no sistema e aplica configurações automaticamente.

---

## ⚙️ Funcionalidades

* 🔍 Busca automática de produtos por código
* 🖱️ Navegação e interação com elementos da interface
* 🔄 Loop contínuo entre produtos
* ⚠️ Tratamento de erros (produtos não encontrados, falhas de carregamento, etc.)
* ▶️ Continuidade da execução mesmo em caso de falhas
* 💾 Salvamento de progresso (último produto processado)

---

## 🛠️ Tecnologias utilizadas

* Python
* Selenium WebDriver
* WebDriver Manager
* VS Code

---

## 📂 Estrutura do projeto

```
📁 automacao_editatar_dados_produto
 ┣ 📄 automacao.py
 ┣ 📄 ultimo_numero.txt
 ┗ 📄 README.md
```

---

## ▶️ Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
```

### 2. Acesse a pasta

```bash
cd automacao_editatar_dados_produto
```

### 3. Instale as dependências

```bash
pip install selenium webdriver-manager
```

### 4. Execute o projeto

```bash
python automacao.py
```

---

## ⚠️ Observações importantes

* O sistema automatizado exige login, portanto é necessário configurar credenciais no código
* O script depende da estrutura HTML da aplicação (mudanças no sistema podem impactar a automação)
* Recomenda-se o uso de `WebDriverWait` para maior estabilidade

---

## 💡 Melhorias futuras

* Implementação de logs detalhados
* Interface para configuração dos parâmetros
* Execução agendada (cron/job)
* Integração com banco de dados
* Relatórios automáticos

---

## 📈 Resultados

A automação proporcionou:

* ⏱️ Redução significativa no tempo de execução
* 🔁 Eliminação de tarefas repetitivas
* 📊 Maior consistência nos dados

---

## 🤝 Contribuição

Sinta-se à vontade para contribuir com melhorias, sugestões ou correções.

---

## 📄 Licença

Este projeto é de uso interno/educacional.

---

## 👨‍💻 Autor

Desenvolvido por **Vitor**
