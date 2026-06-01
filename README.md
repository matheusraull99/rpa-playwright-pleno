# RPA Playwright — Nível Pleno

Mesmo bot do projeto Junior, agora **profissional**: Page Object Pattern, structlog JSON, configuração tipada com pydantic-settings, screenshots em falha, testes pytest.

É o nível que **passa em code review** num time sênior — sem ser overengineered.

## O que esse nível adiciona em relação ao Junior

| Tópico | Junior | Pleno |
|---|---|---|
| Estrutura | 1 arquivo `bot.py` | `core/`, `pages/`, `bots/` |
| Locators | Inline na lógica | Em `LoginPage`, `InventoryPage` |
| Healing | nenhum | `locate_any()` com fallback |
| Logs | `print()` | structlog JSON pra ELK |
| Config | Constantes no código | pydantic-settings + `.env` |
| Erros | `try/except` genérico | Screenshot + HTML + trace.zip em falha |
| Testes | nenhum | pytest + fixtures |

## O que esse nível **ainda não** tem (vai no Senior)

- FastAPI receiver / API REST
- Fila assíncrona / workers paralelos
- Retry com tenacity
- Métricas Prometheus
- Docker Compose

## Stack

- Python 3.11
- Playwright 1.43 (sync)
- pydantic-settings (config tipada)
- structlog (logs JSON)
- pytest + pytest-playwright

## Como rodar

```bash
pip install -r requirements.txt
playwright install chromium
cp .env.example .env
python -m src.bots.sauce_demo

# headless em CI:
HEADLESS=true python -m src.bots.sauce_demo

# testes:
pytest
```

## Estrutura

```
src/
├── core/
│   ├── config.py        Settings tipado via pydantic
│   ├── browser.py       Factory com defaults sensatos
│   ├── healing.py       locate_any — fallback de seletor
│   └── observe.py       run_observed — screenshot/trace em falha
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   └── inventory_page.py
└── bots/
    └── sauce_demo.py
tests/
└── test_login.py
```

## Page Object — exemplo

```python
class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"
    USER  = "#user-name"
    PASS  = "#password"
    LOGIN = "#login-button"

    def login(self, user: str, password: str) -> InventoryPage:
        locate_any(self.page, self.USER, "[data-test='username']").fill(user)
        self.page.locator(self.PASS).fill(password)
        locate_any(self.page, self.LOGIN, "[data-test='login-button']").click()
        self.page.wait_for_url("**/inventory.html", timeout=10_000)
        return InventoryPage(self.page)
```

**Por que vale**: quando o time mudar `#login-button` pra `[data-test='login-button']`, healing acha pelo segundo, você atualiza o primário com calma no próximo PR.

## Screenshots em falha

`run_observed(bot, ctx, page, fn)` envolve o bot inteiro. Se levantar exceção, salva em `runs/2025-05-15T14-22-11_sauce_demo/`:

```
screenshot.png       # print da tela no momento da falha
page_source.html     # DOM pra inspecionar offline
trace.zip            # abrir com: playwright show-trace trace.zip
error.json           # tipo, mensagem, URL
```

## Próximo passo

Quando dominar isso, vá pro **Senior** (`rpa-playwright-senior`) — o bot vira um microsserviço com REST API, workers async paralelos, Redis e métricas Prometheus.
