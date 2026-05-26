# 3P GTI Automação

## Semana 3 — Integração, testes e apresentação

### Entregas
- App completo integrado.
- Tratamento de erros.
- Interface organizada.
- README explicando como executar.
- Apresentação final do grupo.

### Critérios de avaliação
| Critério | Pontuação |
| --- | ---: |
| Interface gráfica funcional e organizada | 2,0 |
| Login e menu principal funcionando | 1,0 |
| Calculadora GUI funcionando | 1,5 |
| Envio de e-mail funcionando | 1,5 |
| Consulta de dólar/euro funcionando | 1,5 |
| Atualização da planilha Excel | 1,5 |
| Tratamento de erros | 1,0 |
| Organização do código e trabalho em equipe | 1,0 |
| **Total** | **10 pontos** |

### Regras técnicas
O projeto deve usar obrigatoriamente:
- `customtkinter`
- `os`
- `requests`
- `openpyxl`

Também pode usar:
- `smtplib`
- `email.message`
- `datetime`
- `tkinter.filedialog`

Não usa banco de dados.

### Como executar
1. Instale as dependências:
   ```bash
   pip install customtkinter requests openpyxl
   ```
2. Abra a pasta do projeto no terminal.
3. Execute o arquivo de login:
   ```bash
   python login.py
   ```
4. Use as credenciais:
   - Usuário: `admin`
   - Senha: `1234`

### Módulos do projeto
- `login.py`: tela de autenticação.
- `menu.py`: interface principal com acesso aos módulos.
- `cambio.py`: consulta de cotações em tempo real.
- `email_auto.py`: envio de e-mail com SMTP.
- `excel_auto.py`: atualização de preços em planilha Excel.
- `Nova pasta/calculadora.py`: calculadora GUI.

### Observações importantes
- Para enviar e-mails, configure as variáveis de ambiente `EMAIL_REMETENTE` e `SENHA_EMAIL`.
- A atualização da planilha exige um arquivo `.xlsx` válido.
- O projeto deve ser aberto em ambiente com suporte a interface gráfica.
