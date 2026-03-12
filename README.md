## Site de Aniversário do APOD da NASA

Este projeto é um site que permite aos usuários inserir sua data de nascimento e ver a _Astronomy Picture of the Day_ (APOD) correspondente, usando os dados da API oficial da NASA.

O projeto é dividido em:
- **Backend**: API em Python usando FastAPI
- **Frontend**: HTML/CSS/JS com interface moderna e responsiva

---

### Estrutura de Diretórios

```text
NASA/
├── backend/
│   ├── main.py           # Servidor FastAPI
│   ├── requirements.txt  # Dependências do Python
│   └── .env              # (Você deve criar) Sua chave de API da NASA
└── frontend/
    ├── index.html        # Página principal
    ├── style.css         # Estilos do site
    └── script.js         # Lógica do frontend
```

> Observação: os nomes das pastas no seu sistema são `backend` e `frontend` (minúsculos).

---

### 🚀 Como Iniciar o Projeto Localmente

#### 1. Preparando o Backend (FastAPI)

O backend foi construído com **Python**, **FastAPI** e **Uvicorn**. O ideal é usar um ambiente virtual (venv).

1. Abra o terminal e navegue até a pasta do backend:

   ```bash
   cd C:\Users\24011793\Desktop\nasa\backend
   ```

2. Crie o ambiente virtual (uma vez só):

   ```bash
   python -m venv venv
   ```

3. Ative o ambiente virtual (PowerShell no Windows):

   ```bash
   .\venv\Scripts\activate
   ```

4. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

5. Configure a API da NASA: crie (ou edite) o arquivo `.env` dentro da pasta `backend` com o conteúdo:

   ```env
   NASA_API_KEY=sua_chave_real_aqui
   ```

   - Se você **não** definir `NASA_API_KEY`, o backend usará automaticamente a chave pública `DEMO_KEY` como fallback.
   - A `DEMO_KEY` tem um limite bem baixo (aprox. 30 requisições/hora), então é altamente recomendado gerar sua própria chave em `api.nasa.gov`.

6. Inicie o servidor backend com Uvicorn:

   ```bash
   uvicorn main:app --reload --host 127.0.0.1 --port 8000
   ```

   O backend ficará rodando em `http://127.0.0.1:8000`.

---

#### 2. Acessando o Frontend

O frontend se comunica com o backend na URL `http://127.0.0.1:8000` (configurado em `script.js`).

Você tem duas formas de abrir o site:

- **Opção recomendada — VS Code Live Server**
  1. Garanta que o backend (`uvicorn main:app --reload`) está rodando.
  2. Abra o VS Code na pasta do projeto.
  3. Vá até a pasta `frontend/`.
  4. Clique com o botão direito em `index.html` e selecione **"Open with Live Server"**.
  5. O Live Server normalmente abre algo como `http://127.0.0.1:5500/frontend/index.html`, que conseguirá se comunicar com `http://127.0.0.1:8000` porque o CORS foi habilitado no backend.

- **Opção alternativa — Abrir o arquivo direto**
  1. Com o backend rodando.
  2. Dê duplo clique em `frontend/index.html` para abrir no navegador.

  > Dependendo do navegador/configuração, essa opção pode ser mais limitada; se algo não funcionar direito, prefira o Live Server.

---

### 🛑 Solução de Problemas Comuns

- **Erro de certificado SSL (SSLCertVerificationError) no backend**
  - Em algumas instalações de Python no Windows, os certificados raiz não estão configurados corretamente.
  - O backend está usando `verify=False` na chamada da API da NASA **apenas para facilitar o desenvolvimento local**.
  - Em ambientes de produção, o ideal é **remover** esse `verify=False` e garantir que os certificados estejam corretos.

- **Não consigo ativar o venv (ExecutionPolicy no PowerShell)**
  - Se o PowerShell disser que scripts estão desabilitados, execute:

    ```powershell
    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
    ```

  - Depois feche e reabra o PowerShell e tente de novo:

    ```powershell
    .\venv\Scripts\activate
    ```

- **Erro de limite diário da API (Too Many Requests / 429)**
  - Se a imagem não carregar e a mensagem de erro mencionar limites excedidos, provavelmente você está usando a `DEMO_KEY`.
  - Vá até `https://api.nasa.gov`, preencha nome, sobrenome e e‑mail para pegar uma chave gratuita.
  - Coloque essa chave no `.env` como `NASA_API_KEY=sua_chave_real_aqui` e reinicie o backend.

---

### ✅ Endpoints principais do backend

- `GET /health`  
  Retorna `{"status": "ok"}` para checar se o servidor está de pé.

- `GET /apod?date=YYYY-MM-DD`  
  Recebe uma data no formato `YYYY-MM-DD` e retorna os dados da APOD (título, data, descrição, tipo de mídia e URL).