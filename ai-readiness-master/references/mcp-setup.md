# Configuração dos MCPs GEO no OpenCode

Esta biblioteca integra dois servidores MCP remotos somente para leitura. A auditoria Website AI Score não tem MCP/API oficial documentado; ela continua sendo feita pela interface web. O quarto auditor, Geeks Accelerator, é um CLI read-only.

## Servidores

| Nome | Endpoint | Permissão |
|---|---|---|
| Cloudflare Agent Readiness | `https://isitagentready.com/mcp` | Scan público com `scan_site`; não altera o site auditado |
| Convertlyft Agent Readiness | `https://mcp.convertlyft.com/mcp?read_only=true` | Apenas ferramentas read-only do servidor; limite e disponibilidade do scan público dependem do provedor |

O arquivo `opencode.json` na raiz deste repositório já registra esses dois servidores para o workspace. A configuração só passa a ser usada quando este repositório é aberto no OpenCode; ela não configura outros editores, outros clones ou a conta ChatGPT.

## Instalação em outro workspace OpenCode

No diretório do projeto:
```bash
opencode mcp add cloudflare-agent-readiness --url https://isitagentready.com/mcp
opencode mcp add convertlyft-agent-readiness --url 'https://mcp.convertlyft.com/mcp?read_only=true'
opencode mcp list
```

Para registro global do usuário, o OpenCode aceita `--global`; prefira configurar por projeto para não carregar ferramentas desnecessárias em todos os trabalhos.

## Configuração manual

Mescle este bloco em `opencode.json` ou `opencode.jsonc` do projeto. Não sobrescreva configurações `mcp` que já existam:
```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "cloudflare-agent-readiness": {
        "type": "remote",
        "url": "https://isitagentready.com/mcp"
      },
      "convertlyft-agent-readiness": {
        "type": "remote",
        "url": "https://mcp.convertlyft.com/mcp?read_only=true"
      }
    }
  }
}
```

Depois, execute `opencode mcp list` e confirme `connected` para cada servidor. Se o provedor exigir OAuth ou negar o acesso, siga o fluxo oficial no cliente e reavalie os escopos. Não remova `read_only=true` do Convertlyft para esta tarefa.

## O que não fica conectado por este arquivo

- Website AI Score: auditoria gratuita pela UI `https://www.websiteaiscore.com/`; não foi encontrado endpoint MCP/API oficial para executar os 61 checks.
- Geeks Accelerator: CLI `npx readiness-audit@2 <dominio> --json`; precisa de Node compatível.
- MCPs desta configuração não alteram arquivos do site, não abrem PRs e não fazem deploy. São fontes de diagnóstico; as alterações no projeto são feitas separadamente no GitHub.

## Cotas e limites

- Cloudflare e Convertlyft são serviços externos. Respeite rate limits, disponibilidade e alterações de protocolo descritos pelos provedores.
- O Convertlyft anuncia limites para ferramentas públicas sem login. Não faça tentativas repetidas após HTTP 429; leia headers de rate limit e espere a janela indicada.
- Nenhuma conta, plano ou compra deve ser criada para completar uma auditoria sem autorização explícita.
- Nunca inclua segredos, cookies, headers de autorização ou dados pessoais nos relatórios compartilhados.
