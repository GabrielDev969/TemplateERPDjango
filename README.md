# TemplateERP — Boilerplate Django para Sistemas Corporativos

Boilerplate pronto para uso de sistemas ERP/CRM de empresa única, construído com **Django 6**, **Tailwind CSS** e **HTMX**. Inclui autenticação por e-mail, matriz de permissões (RBAC) e interface moderna com interações em tempo real sem recarregamento de página.

---

## Índice

1. [Visão Geral](#visão-geral)
2. [Stack Tecnológico](#stack-tecnológico)
3. [Pré-requisitos](#pré-requisitos)
4. [Início Rápido (Ambiente Local)](#início-rápido-ambiente-local)
5. [Início Rápido (Docker)](#início-rápido-docker)
6. [Estrutura de Diretórios](#estrutura-de-diretórios)
7. [Configuração de Variáveis de Ambiente](#configuração-de-variáveis-de-ambiente)
8. [Sistema de Autenticação](#sistema-de-autenticação)
9. [Matriz de Permissões (RBAC)](#matriz-de-permissões-rbac)
10. [Padrões HTMX Implementados](#padrões-htmx-implementados)
11. [Templates e Herança](#templates-e-herança)
12. [Como Estender o Boilerplate](#como-estender-o-boilerplate)
13. [Deploy em Produção](#deploy-em-produção)
14. [Tailwind CSS em Produção](#tailwind-css-em-produção)
15. [Solução de Problemas](#solução-de-problemas)

---

## Visão Geral

Este boilerplate resolve os problemas mais comuns ao iniciar um sistema corporativo em Django:

- **Autenticação por e-mail** — sem username, pronto para uso empresarial
- **Grupos e permissões dinâmicos** — Administrador, Gerente e Operador pré-configurados
- **Interface moderna** — sidebar responsiva, topbar, flash messages automáticos
- **HTMX integrado** — busca em tempo real, exclusão sem reload, modais dinâmicos
- **Configuração segura** — variáveis de ambiente com `python-decouple`, sem segredos no código
- **Docker pronto** — `docker compose up` sobe toda a aplicação com PostgreSQL

---

## Stack Tecnológico

| Camada | Tecnologia | Versão |
|--------|-----------|--------|
| Framework | Django | 6.0.6 |
| Runtime | Python | 3.14.5 |
| Frontend CSS | Tailwind CSS (Play CDN) | — |
| Interatividade | HTMX | 2.0.4 |
| Banco (dev) | SQLite | — |
| Banco (prod) | PostgreSQL | 16 |
| Servidor WSGI | Gunicorn | 26.0.0 |
| Env vars | python-decouple | 3.8 |
| Driver PG | psycopg2-binary | 2.9.12 |
| HTMX helper | django-htmx | 1.27.0 |

---

## Pré-requisitos

### Para desenvolvimento local
- Python 3.12+
- `pip` e `venv`

### Para uso com Docker
- Docker Desktop (ou Docker Engine + Compose plugin)

---

## Início Rápido (Ambiente Local)

### 1. Clonar e preparar o ambiente

```bash
git clone <url-do-repo> templateerp
cd templateerp

python -m venv venv
source venv/bin/activate          # Linux/macOS
# venv\Scripts\activate           # Windows
```

### 2. Instalar dependências

```bash
pip install -r requirements.txt
```

### 3. Configurar variáveis de ambiente

```bash
cp .env.example .env
```

Abra o arquivo `.env` e ajuste ao menos a `SECRET_KEY`:

```
SECRET_KEY=cole-aqui-uma-chave-longa-e-aleatoria
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
USE_POSTGRES=False
```

> **Dica:** gere uma chave segura com o comando:
> ```bash
> python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
> ```

### 4. Criar as tabelas e grupos de permissão

```bash
python manage.py migrate
python manage.py seed_groups
```

### 5. Criar o superusuário

```bash
python manage.py createsuperuser --email admin@empresa.com
```

O comando pedirá apenas **e-mail** e **senha** (não há campo username).

### 6. Iniciar o servidor

```bash
python manage.py runserver
```

Acesse **http://localhost:8000** — você será redirecionado para a tela de login.

---

## Início Rápido (Docker)

### 1. Configurar variáveis de ambiente

```bash
cp .env.example .env
# Edite .env com suas configurações (SECRET_KEY obrigatório)
```

### 2. Subir os containers

```bash
docker compose up --build
```

O comando de inicialização do container web já executa automaticamente:
- `python manage.py migrate`
- `python manage.py seed_groups`
- `python manage.py collectstatic --noinput`
- `gunicorn TemplateERP.wsgi:application`

### 3. Criar o superusuário (em outro terminal)

```bash
docker compose exec web python manage.py createsuperuser --email admin@empresa.com
```

Acesse **http://localhost:8000**

### Parar os containers

```bash
docker compose down           # para e mantém os dados
docker compose down -v        # para e apaga os volumes (banco zerado)
```

---

## Estrutura de Diretórios

```
TemplateERP/
│
├── .env                          # Variáveis de ambiente (NÃO commitar)
├── .env.example                  # Template do .env para documentar as variáveis
├── .gitignore
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── manage.py
│
├── TemplateERP/                  # Pacote de configuração do projeto
│   ├── settings.py               # Configurações centrais (decouple, auth, HTMX)
│   ├── urls.py                   # Roteamento raiz
│   ├── wsgi.py
│   └── asgi.py
│
├── accounts/                     # App de autenticação e usuários
│   ├── models.py                 # CustomUser (email como identificador)
│   ├── backends.py               # EmailBackend
│   ├── forms.py                  # Formulários com classes Tailwind
│   ├── views.py                  # Login / Logout
│   ├── urls.py                   # Rotas de auth
│   ├── admin.py                  # Admin customizado sem username
│   ├── migrations/
│   ├── management/
│   │   └── commands/
│   │       └── seed_groups.py    # Comando para criar os 3 grupos RBAC
│   └── templates/
│       └── accounts/
│           ├── login.html
│           ├── password_reset_form.html
│           ├── password_reset_done.html
│           ├── password_reset_confirm.html
│           ├── password_reset_complete.html
│           ├── password_reset_email.html   # corpo do e-mail
│           └── password_reset_subject.txt
│
├── core/                         # App principal do sistema
│   ├── views.py                  # Dashboard + CRUD de usuários com HTMX
│   ├── urls.py
│   ├── models.py                 # (vazio — adicione seus modelos aqui)
│   ├── migrations/
│   └── templates/
│       ├── base.html             # Layout mestre (sidebar + topbar + flash)
│       └── core/
│           ├── dashboard.html    # Página inicial com cards de estatísticas
│           ├── user_list.html    # Listagem com busca HTMX
│           └── partials/
│               ├── user_table_rows.html   # Fragmento HTMX da tabela
│               └── user_form_modal.html   # Modal de criar/editar
│
├── static/
│   ├── css/main.css              # Overrides CSS (Tailwind cuida do resto)
│   └── js/app.js                 # JS mínimo (auto-dismiss de mensagens)
│
└── templates/
    ├── 404.html
    └── 500.html
```

---

## Configuração de Variáveis de Ambiente

O arquivo `.env` controla todo o comportamento da aplicação. Copie `.env.example` e ajuste:

```ini
# OBRIGATÓRIO — gere uma chave única para cada ambiente
SECRET_KEY=sua-chave-secreta-longa-e-aleatoria

# True em desenvolvimento, False em produção
DEBUG=True

# Hosts separados por vírgula
ALLOWED_HOSTS=localhost,127.0.0.1

# False → SQLite (dev local); True → PostgreSQL (docker/produção)
USE_POSTGRES=False

# Configurações do PostgreSQL (usadas quando USE_POSTGRES=True)
DB_ENGINE=django.db.backends.postgresql
DB_NAME=templateerp
DB_USER=erp_user
DB_PASSWORD=erp_pass
DB_HOST=localhost
DB_PORT=5432

# Backend de e-mail:
# console → imprime no terminal (desenvolvimento)
# smtp   → configure EMAIL_HOST, EMAIL_PORT, etc.
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

### Como as variáveis são lidas

O `settings.py` usa `python-decouple` para ler o `.env`:

```python
from decouple import config, Csv

SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost', cast=Csv())
```

Isso garante que **nenhum segredo** fique hardcoded no código.

---

## Sistema de Autenticação

### Modelo de usuário customizado (`accounts/models.py`)

O `CustomUser` herda de `AbstractUser` com as seguintes modificações:

```
username = None         → campo removido completamente do banco
email               → identificador único (USERNAME_FIELD)
first_name          → herdado do AbstractUser
last_name           → herdado do AbstractUser
cpf                 → CharField(max_length=14), opcional
phone               → CharField(max_length=20), opcional
department          → CharField(max_length=100), opcional
```

**Por que `username = None`?**
Definir `username = None` na classe remove o campo da migração e do banco de dados completamente. É mais limpo do que manter um campo `username` nullable e sem uso.

### Criação de usuários

**Via terminal (superusuário):**
```bash
python manage.py createsuperuser --email admin@empresa.com
```

**Via interface web:**
Usuários com permissão `accounts.add_customuser` podem criar usuários pelo modal em `/users/`.

**Via código:**
```python
from django.contrib.auth import get_user_model
User = get_user_model()

# Usuário comum
user = User.objects.create_user(
    email='joao@empresa.com',
    password='senha123',
    first_name='João',
    department='TI',
)

# Superusuário
admin = User.objects.create_superuser(
    email='admin@empresa.com',
    password='senha_forte',
)
```

### Backend de autenticação

O `settings.py` registra apenas um backend:

```python
AUTHENTICATION_BACKENDS = ['accounts.backends.EmailBackend']
```

Isso garante que a autenticação funcione **exclusivamente por e-mail**, sem fallback para username.

### Fluxo de login e redirecionamentos

```python
LOGIN_URL          = 'accounts:login'         # onde ir se não autenticado
LOGIN_REDIRECT_URL = 'core:dashboard'         # após login bem-sucedido
LOGOUT_REDIRECT_URL = 'accounts:login'        # após logout
```

Views desprotegidas precisam do decorator ou mixin:

```python
# Function-based view
from django.contrib.auth.decorators import login_required

@login_required
def minha_view(request):
    ...

# Class-based view
from django.contrib.auth.mixins import LoginRequiredMixin

class MinhaView(LoginRequiredMixin, View):
    ...
```

### Recuperação de senha

O fluxo completo de recuperação de senha está configurado em `/accounts/password-reset/`. Para que o envio de e-mail funcione em produção, configure o backend SMTP no `.env`:

```ini
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.seu-provedor.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=noreply@empresa.com
EMAIL_HOST_PASSWORD=senha-do-smtp
DEFAULT_FROM_EMAIL=noreply@empresa.com
```

---

## Matriz de Permissões (RBAC)

### Os três grupos

| Grupo | Adicionar | Editar | Excluir | Visualizar |
|-------|:---------:|:------:|:-------:|:----------:|
| **Administrador** | ✅ | ✅ | ✅ | ✅ |
| **Gerente** | ✅ | ✅ | ❌ | ✅ |
| **Operador** | ✅ | ❌ | ❌ | ✅ |

Os grupos são criados/atualizados com o comando:

```bash
python manage.py seed_groups
```

O comando é **idempotente** — pode ser rodado múltiplas vezes sem duplicar dados. Execute-o após todo `deploy` que adicione novos models ao sistema.

### Atribuindo um grupo a um usuário

**Via Django Admin (`/admin/`):**
1. Acesse `Usuários → [usuário]`
2. Na seção **Permissões**, selecione o grupo desejado

**Via código:**
```python
from django.contrib.auth.models import Group
from django.contrib.auth import get_user_model

User = get_user_model()
user = User.objects.get(email='joao@empresa.com')
grupo = Group.objects.get(name='Gerente')
user.groups.set([grupo])
```

### Protegendo views com permissões

```python
from django.contrib.auth.mixins import PermissionRequiredMixin

class ProdutoDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Produto
    permission_required = 'minha_app.delete_produto'
    # raise_exception=True → retorna 403 ao invés de redirecionar para login
```

### Ocultando elementos na interface

Use as diretivas nativas do Django nos templates:

```html
<!-- Exibe o botão apenas para quem pode excluir -->
{% if perms.minha_app.delete_produto %}
<button>Excluir</button>
{% endif %}

<!-- Exibe seção apenas para Administradores -->
{% if request.user.groups.all|first == 'Administrador' %}
<div>Seção restrita</div>
{% endif %}

<!-- Verifica múltiplas permissões -->
{% if perms.minha_app.add_produto and perms.minha_app.change_produto %}
<a href="...">Gerenciar produtos</a>
{% endif %}
```

### Adicionando permissões de novos models ao seed

Quando criar um novo model, inclua o `app_label` correspondente em `seed_groups.py`:

```python
# accounts/management/commands/seed_groups.py
OPERATIONAL_APP_LABELS = ['accounts', 'core', 'auth', 'minha_nova_app']
```

Em seguida, rode `python manage.py seed_groups` novamente.

---

## Padrões HTMX Implementados

### Como o HTMX recebe o CSRF token

O `base.html` injeta o token CSRF em **todas** as requisições HTMX via atributo na tag `<body>`:

```html
<body hx-headers='{"X-CSRFToken": "{{ csrf_token }}"}'>
```

Isso elimina a necessidade de `{% csrf_token %}` em cada formulário de partials HTMX.

### Padrão 1 — Busca em tempo real

A view serve a página completa ou apenas o fragmento da tabela dependendo se é uma requisição HTMX:

```python
# core/views.py
class UserListView(LoginRequiredMixin, ListView):
    def get_template_names(self):
        if self.request.headers.get('HX-Request'):
            return ['core/partials/user_table_rows.html']  # só as linhas
        return ['core/user_list.html']                      # página completa
```

No template, o input de busca dispara a requisição com 500ms de debounce:

```html
<input
    type="search"
    name="q"
    hx-get="{% url 'core:user_list' %}"
    hx-trigger="keyup changed delay:500ms, search"
    hx-target="#table-body"
    hx-swap="innerHTML"
    hx-include="[name='q']">
```

### Padrão 2 — Exclusão de linha com animação

**Atenção:** o servidor deve retornar **HTTP 200 com corpo vazio** — não 204. Com 204 (No Content), o HTMX não executa o swap.

```python
# core/views.py
class UserDeleteView(...):
    def form_valid(self, form):
        self.object.delete()
        if self.request.headers.get('HX-Request'):
            return HttpResponse('')  # 200 vazio → HTMX remove o <tr>
```

No template, cada linha tem um `id` único e o botão aponta para ela:

```html
<tr id="user-row-{{ user.pk }}">
    ...
    <button
        hx-delete="{% url 'core:user_delete' user.pk %}"
        hx-target="#user-row-{{ user.pk }}"
        hx-swap="outerHTML swap:300ms"
        hx-confirm="Tem certeza?">
        Remover
    </button>
</tr>
```

A animação de saída é definida no CSS (`static/css/main.css`):

```css
.htmx-swapping {
    animation: fadeOut 0.3s ease-out forwards;
}
```

### Padrão 3 — Modal dinâmico (criar / editar)

O botão "Novo" carrega o formulário via GET no container do modal:

```html
<button
    hx-get="{% url 'core:user_create' %}"
    hx-target="#modal-container"
    hx-swap="innerHTML">
    Novo usuário
</button>

<!-- Container vazio no final da página -->
<div id="modal-container"></div>
```

O botão "Editar" usa o mesmo padrão, passando o `pk`:

```html
<button
    hx-get="{% url 'core:user_update' user.pk %}"
    hx-target="#modal-container"
    hx-swap="innerHTML">
    Editar
</button>
```

Ao submeter o formulário no modal, se a validação passar, a view retorna um redirect via header HTMX:

```python
def form_valid(self, form):
    super().form_valid(form)
    if self.request.headers.get('HX-Request'):
        response = HttpResponse(status=204)
        response['HX-Redirect'] = str(self.success_url)
        return response
```

Se a validação falhar, o modal é re-renderizado com os erros:

```python
def form_invalid(self, form):
    if self.request.headers.get('HX-Request'):
        return self.render_to_response(self.get_context_data(form=form))
    return super().form_invalid(form)
```

---

## Templates e Herança

### Hierarquia

```
base.html                     ← layout mestre (sidebar, topbar, flash messages)
└── core/dashboard.html       ← {% extends 'base.html' %}
└── core/user_list.html       ← {% extends 'base.html' %}

accounts/login.html           ← standalone (sem extends — página de login isolada)
accounts/password_reset_*.html ← standalone
```

### Blocos disponíveis no `base.html`

| Bloco | Onde | Uso |
|-------|------|-----|
| `{% block title %}` | `<title>` | Título da aba do navegador |
| `{% block extra_head %}` | `<head>` antes do `</head>` | CSS adicionais, meta tags |
| `{% block content %}` | `<main>` | Conteúdo principal da página |
| `{% block extra_scripts %}` | antes de `</body>` | Scripts JavaScript adicionais |

### Exemplo de página nova

```html
{% extends 'base.html' %}

{% block title %}Produtos — TemplateERP{% endblock %}

{% block content %}
<h1 class="text-2xl font-bold text-gray-900">Produtos</h1>

<div class="mt-6">
    <!-- seu conteúdo aqui -->
</div>
{% endblock %}
```

### Adicionando item ao menu lateral

Edite `core/templates/base.html` na seção de navegação:

```html
{% if perms.minha_app.view_produto %}
<li>
    <a href="{% url 'minha_app:produto_list' %}"
       class="{% if request.resolver_match.url_name == 'produto_list' %}bg-indigo-800 text-white{% else %}text-indigo-200 hover:bg-indigo-600 hover:text-white{% endif %} group flex gap-x-3 rounded-md p-2 text-sm font-semibold leading-6 transition-colors">
        <!-- Ícone SVG (opcional) -->
        Produtos
    </a>
</li>
{% endif %}
```

---

## Como Estender o Boilerplate

### Criando uma nova funcionalidade (passo a passo)

Exemplo: adicionar um módulo de **Clientes**.

#### 1. Criar o app

```bash
python manage.py startapp clientes
```

#### 2. Registrar no `settings.py`

```python
INSTALLED_APPS = [
    ...
    'accounts',
    'core',
    'clientes',   # adicione aqui
]
```

#### 3. Definir o model (`clientes/models.py`)

```python
from django.db import models

class Cliente(models.Model):
    razao_social = models.CharField(max_length=200)
    cnpj = models.CharField(max_length=18, unique=True)
    email = models.EmailField(blank=True)
    telefone = models.CharField(max_length=20, blank=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['razao_social']
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'

    def __str__(self):
        return self.razao_social
```

#### 4. Criar e aplicar a migração

```bash
python manage.py makemigrations clientes
python manage.py migrate
```

#### 5. Atualizar o seed de grupos

```python
# accounts/management/commands/seed_groups.py
OPERATIONAL_APP_LABELS = ['accounts', 'core', 'auth', 'clientes']
```

```bash
python manage.py seed_groups
```

#### 6. Criar as views (`clientes/views.py`)

```python
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.http import HttpResponse
from .models import Cliente
from .forms import ClienteForm

class ClienteListView(LoginRequiredMixin, ListView):
    model = Cliente
    template_name = 'clientes/cliente_list.html'
    context_object_name = 'clientes'
    paginate_by = 20

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get('q', '').strip()
        if q:
            qs = qs.filter(razao_social__icontains=q)
        return qs

    def get_template_names(self):
        if self.request.headers.get('HX-Request'):
            return ['clientes/partials/cliente_table_rows.html']
        return [self.template_name]

class ClienteDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Cliente
    permission_required = 'clientes.delete_cliente'
    http_method_names = ['post', 'delete']

    def form_valid(self, form):
        self.object.delete()
        if self.request.headers.get('HX-Request'):
            return HttpResponse('')
        return redirect(reverse_lazy('clientes:cliente_list'))
```

#### 7. Criar URLs (`clientes/urls.py`)

```python
from django.urls import path
from . import views

app_name = 'clientes'

urlpatterns = [
    path('', views.ClienteListView.as_view(), name='cliente_list'),
    path('create/', views.ClienteCreateView.as_view(), name='cliente_create'),
    path('<int:pk>/edit/', views.ClienteUpdateView.as_view(), name='cliente_update'),
    path('<int:pk>/delete/', views.ClienteDeleteView.as_view(), name='cliente_delete'),
]
```

#### 8. Incluir no URL raiz (`TemplateERP/urls.py`)

```python
urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('', include('core.urls', namespace='core')),
    path('clientes/', include('clientes.urls', namespace='clientes')),  # novo
]
```

#### 9. Criar os templates

```
clientes/templates/clientes/
├── cliente_list.html              # {% extends 'base.html' %}
└── partials/
    ├── cliente_table_rows.html    # fragmento HTMX
    └── cliente_form_modal.html    # modal de criar/editar
```

Copie `core/templates/core/user_list.html` como ponto de partida e adapte para o modelo `Cliente`.

#### 10. Adicionar ao menu lateral

Em `core/templates/base.html`, adicione dentro do `<ul>` de navegação:

```html
{% if perms.clientes.view_cliente %}
<li>
    <a href="{% url 'clientes:cliente_list' %}"
       class="{% if request.resolver_match.url_name == 'cliente_list' %}bg-indigo-800 text-white{% else %}text-indigo-200 hover:bg-indigo-600 hover:text-white{% endif %} group flex gap-x-3 rounded-md p-2 text-sm font-semibold leading-6 transition-colors">
        Clientes
    </a>
</li>
{% endif %}
```

---

## Deploy em Produção

### Lista de verificação antes do deploy

```bash
# 1. Altere o .env de produção
DEBUG=False
ALLOWED_HOSTS=seu-dominio.com.br
USE_POSTGRES=True
SECRET_KEY=chave-longa-e-unica-de-producao

# 2. Verifique as configurações de segurança
python manage.py check --deploy

# 3. Colete os arquivos estáticos
python manage.py collectstatic --noinput

# 4. Aplique as migrações
python manage.py migrate

# 5. Crie os grupos
python manage.py seed_groups
```

### Configurações de segurança para produção

Adicione ao `settings.py` (ou controle pelo `.env`):

```python
if not DEBUG:
    SECURE_HSTS_SECONDS = 31536000
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_BROWSER_XSS_FILTER = True
```

---

## Tailwind CSS em Produção

O boilerplate usa o **Play CDN do Tailwind** (`cdn.tailwindcss.com`), que é adequado para desenvolvimento mas **não deve ser usado em produção** por questões de performance e tamanho.

### Configuração do build para produção

#### 1. Instalar Node.js e o Tailwind CLI

```bash
npm init -y
npm install -D tailwindcss
npx tailwindcss init
```

#### 2. Configurar `tailwind.config.js`

```javascript
/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './**/*.html',
    './**/*.py',
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
```

#### 3. Adicionar diretivas ao `static/css/main.css`

```css
@tailwind base;
@tailwind components;
@tailwind utilities;
```

#### 4. Gerar o CSS de produção

```bash
npx tailwindcss -i ./static/css/main.css -o ./static/css/output.css --minify
```

#### 5. Atualizar `base.html`

Substitua o `<script>` do Play CDN pela tag de CSS compilado:

```html
<!-- Remova isto: -->
<script src="https://cdn.tailwindcss.com"></script>

<!-- Adicione isto: -->
{% load static %}
<link rel="stylesheet" href="{% static 'css/output.css' %}">
```

---

## Solução de Problemas

### Erro: `AUTH_USER_MODEL refers to model 'accounts.CustomUser' that has not been installed`

**Causa:** O app `accounts` não está em `INSTALLED_APPS` ou foi registrado depois de um app que já referencia o model de usuário.

**Solução:** Confirme que `'accounts'` aparece em `INSTALLED_APPS` no `settings.py` antes de `'core'` e outros apps locais.

---

### Erro: `Table 'auth_user' doesn't exist` ou similar

**Causa:** As migrações foram aplicadas antes de definir `AUTH_USER_MODEL`.

**Solução:** Apague o banco de dados e reaplique as migrações:

```bash
rm db.sqlite3
python manage.py migrate
python manage.py seed_groups
```

> Com PostgreSQL, drope e recrie o banco antes de migrar.

---

### Login não funciona após definir `AUTH_USER_MODEL`

**Causa:** O `AUTHENTICATION_BACKENDS` não está configurado ou aponta para o backend errado.

**Solução:** Verifique no `settings.py`:

```python
AUTHENTICATION_BACKENDS = ['accounts.backends.EmailBackend']
```

---

### `seed_groups` retorna "0 permissões"

**Causa:** O comando foi executado antes de `migrate`, então as permissões ainda não existem no banco.

**Solução:** Execute sempre nesta ordem:

```bash
python manage.py migrate
python manage.py seed_groups
```

---

### HTMX não envia o token CSRF (erro 403)

**Causa:** O atributo `hx-headers` no `<body>` não está presente ou o `{{ csrf_token }}` não está sendo renderizado.

**Solução:** Confirme que o `base.html` possui:

```html
<body hx-headers='{"X-CSRFToken": "{{ csrf_token }}"}'>
```

E que o context processor `django.template.context_processors.request` está em `TEMPLATES` no `settings.py`.

---

### O botão de excluir não remove a linha (HTMX)

**Causa:** A view está retornando HTTP 204 em vez de HTTP 200.

**Solução:** O `hx-swap="outerHTML"` exige um response 200. Use:

```python
return HttpResponse('')  # 200 com corpo vazio — correto
# NÃO use:
# return HttpResponse(status=204)  # suprime o swap
```

---

### Tailwind não aplica as classes nos templates

**Causa:** Ao usar o Play CDN, as classes são geradas em tempo real pelo navegador. Se estiver com o build CLI, o `tailwind.config.js` pode não estar escaneando os arquivos `.html` corretos.

**Solução (Play CDN):** Não há ação necessária — o CDN lê o DOM e gera as classes automaticamente.

**Solução (build CLI):** Atualize o `content` no `tailwind.config.js`:

```javascript
content: ['./**/*.html', './**/*.py'],
```

E rode o build novamente:

```bash
npx tailwindcss -i ./static/css/main.css -o ./static/css/output.css --watch
```

---

## Licença

Este boilerplate é de uso interno da GSS Innovations. Adapte livremente para seus projetos.
