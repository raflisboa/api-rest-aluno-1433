# API REST — Laboratório de Computação em Nuvem

**Status:** Arquivado / Estudo · **Stack:** Python | Flask | Docker · **Licença:** MIT

## Objetivo

Implementar uma API REST stateless em Flask, containerizada com Docker e acompanhada de testes automatizados e evidências de execução para laboratório prático de Computação em Nuvem.

## Arquitetura e tecnologias

- **Linguagem / Framework:** Python e Flask.
- **Containerização:** Docker (`Dockerfile` e `.dockerignore`).
- **Automação (CI):** workflow em `.github/workflows/`.
- **Testes:** suíte em `test_app.py`.

## Estrutura do repositório

```text
.
├── .github/workflows/   # Pipeline de integração contínua
├── evidencias/          # Evidências de execução do laboratório
├── .dockerignore        # Exclusões de build Docker
├── .gitignore           # Exclusões Git
├── app.py               # Aplicação Flask principal
├── Dockerfile           # Definição da imagem Docker
├── LICENSE              # Licença MIT
├── README.md            # Documentação do repositório
└── test_app.py          # Testes automatizados da API
```

## Como executar e publicar

Execução local com Python ou via container Docker a partir de `Dockerfile`:

```bash
docker build -t api-rest-flask .
docker run -p 5000:5000 api-rest-flask
```

Consulte `app.py` e `test_app.py` para detalhes dos endpoints e da execução dos testes.

## Links úteis

- **Portfólio:** [raflisboa.github.io/site](https://raflisboa.github.io/site/)

## Licença e contato

Distribuído sob a licença **MIT** (consulte `LICENSE`).

- **E-mail:** rafael.lisboa0@gmail.com
- **LinkedIn:** [linkedin.com/in/raflisboa](https://www.linkedin.com/in/raflisboa/)
