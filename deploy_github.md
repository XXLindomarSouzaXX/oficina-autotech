# Como fazer deploy no GitHub para o projeto Oficina AutoTech

Este guia mostra como publicar o projeto no GitHub e deixá-lo pronto para ser visto por outras pessoas.

## 1. Criar um repositório no GitHub

1. Acesse https://github.com
2. Clique em "New repository"
3. Dê um nome para o projeto, por exemplo:
   - `oficina-autotech`
4. Marque a opção "Public" se quiser que qualquer pessoa veja
5. Clique em "Create repository"

## 2. Enviar o projeto para o GitHub

No terminal, dentro da pasta do projeto, execute:

```bash
cd /home/lindomarsouza/trabalhoBanco

git init
git add .
git commit -m "Primeiro commit"
git branch -M main
git remote add origin https://github.com/SEU_USUARIO/oficina-autotech.git
git push -u origin main
```

Substitua `SEU_USUARIO` pelo seu nome de usuário do GitHub.

## 3. Adicionar um arquivo README

O projeto já tem uma documentação em:

- [documentacao/README.md](README.md)

Você pode usar esse conteúdo como base para o README do repositório no GitHub.

## 4. Fazer o projeto ficar acessível online

Para que outras pessoas consigam ver e usar o projeto, o ideal é publicar em uma plataforma como:

- Render
- Railway
- Fly.io
- Heroku
- Vercel (mais comum para frontend, mas não ideal para Flask puro)

### Exemplo com Render

1. Acesse https://render.com
2. Crie uma conta
3. Clique em "New +" → "Web Service"
4. Conecte seu repositório do GitHub
5. Escolha a pasta do projeto
6. Defina:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python app.py`
7. Clique em "Create Web Service"

## 5. Criar o arquivo requirements.txt

Para deploy, é importante ter um arquivo com as dependências do projeto. Crie um arquivo chamado `requirements.txt` com o conteúdo:

```txt
Flask==3.1.3
```

Depois rode:

```bash
pip install -r requirements.txt
```

## 6. Importante para o deploy

O app atual usa:

```python
app.run(debug=True)
```

Para deploy, isso precisa ser ajustado para:

```python
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

## 7. Próximo passo recomendado

Se quiser, eu posso ajustar o projeto para ficar pronto para deploy completo no Render ou Railway.
