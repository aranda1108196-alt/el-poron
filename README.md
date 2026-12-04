# Social Media Automation

Script em Python para organizar e agendar publicações no Instagram e Facebook usando a Meta Graph API.

## Requisitos

- Python 3.10 ou superior
- Conta profissional do Instagram vinculada a uma Página do Facebook (para o fluxo Instagram)
- Aplicativo Meta configurado, permissões e token válidos
- Imagem hospedada em URL HTTPS publicamente acessível para publicações no Instagram

## Instalação

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

Copie `.env.example` para `.env` e preencha os dados da Meta.

## Agendar publicações

Edite `data/posts.json`. Cada publicação precisa de:
- `id`: identificador único
- `platform`: `instagram` ou `facebook`
- `caption`: texto da publicação
- `image_url`: URL HTTPS pública da imagem (obrigatória para Instagram nesta versão)
- `scheduled_at`: data/hora ISO 8601 com fuso, por exemplo `2026-12-05T10:00:00-03:00`
- `status`: `pending`

Inicie o agendador:

```bash
python main.py
```

O programa verifica a fila a cada 30 segundos. Para tentar processar imediatamente todos os posts pendentes:

```bash
python main.py --once
```

## Importante

- A publicação só funciona depois de configurar as credenciais e permissões corretas da Meta.
- Não use URLs de imagem privadas, temporárias ou que exijam login.
- O script marca uma publicação como `failed` quando a API retorna erro. Corrija o problema e altere o status para `pending` para tentar novamente.
- Mantenha o `.env` fora do Git.
- Respeite os termos, limites e políticas de cada plataforma.
- Esta é uma base inicial: não inclui publicação no TikTok, YouTube ou X. Cada plataforma exige integração própria e permissões específicas.
- Teste primeiro com conteúdo não sensível e uma conta de teste.

## Estrutura

```text
social_media_automation/
├── main.py
├── publisher.py
├── scheduler.py
├── queue_manager.py
├── requirements.txt
├── .env.example
├── data/posts.json
└── logs/
```

## Claude AI

A chave `ANTHROPIC_API_KEY` está reservada para uma próxima etapa. A integração poderá gerar legendas, hashtags e roteiros, mas a publicação continuará dependendo das APIs oficiais das plataformas.
