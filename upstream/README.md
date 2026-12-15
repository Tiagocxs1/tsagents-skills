# Upstream sources

This directory contains Git submodules pointing to the original upstream projects. Do not edit files inside these submodules as part of TS Digitais adaptations.

To retrieve the full upstream source trees:

```bash
git submodule update --init --recursive
```

The exact source URLs, license notes, usage guidance and pinned revisions are documented in [docs/UPSTREAM-ARSENAL.md](../docs/UPSTREAM-ARSENAL.md).

## Referências de apresentações e propostas

| Submodule | Origem | Licença | Commit fixado |
|---|---|---|---|
| frontend-slides | https://github.com/zarazhangrui/frontend-slides | MIT | 9906a34d640d2111f724544cbc50f7f130569ae1 |
| guizang-ppt-skill | https://github.com/op7418/guizang-ppt-skill | AGPL-3.0 | 93d21bf4a73a851907a6eb00acbf30618236667a |
| pptx-tools | https://github.com/jongalloway/pptx-tools | MIT | ccd99730d6274365284dbcc288b207bece4fc549 |

ppt-master não é submodule porque seu upstream é grande; instalar somente a Skill com a CLI documentada em docs/PRESENTATION-TOOLING.md. A referência de proposta contract-and-proposal-writer já está no submodule alireza-claude-skills.


## Fiscal e contabilidade brasileira

| Submodule | Origem | Licença | Commit fixado |
|---|---|---|---|
| financeailab-skills-financas-br | https://github.com/financeailab/skills-financas-br | Apache-2.0 (LICENSE e NOTICE no upstream) | c6473ca79c003036e6c9fb3a3a05f81275db15c3 |
| mcp-fiscal-brasil | https://github.com/DeHor-Labs/mcp-fiscal-brasil | MIT | 6e7ff3807dfa69044829243bb8f5ed8ae2d3f7c7 |
| awesome-ia-contabilidade | https://github.com/ciro-maciel/awesome-ia-contabilidade | CC0-1.0 | 19147dd39583c73f4d9c416757ff1a02111e65fd |
| awesome-mcp-brasil-ciro | https://github.com/ciro-maciel/awesome-mcp-brasil | CC0-1.0 | 935b345d4a6295191d6ed0fa866b8d0a22af6ec3 |
| mcp-brasil (já existente) | https://github.com/Mcp-Brasil/mcp-brasil | MIT | 2efb258370b125bbf190884283ae10f209b9d335 |
| asaas-mcp (já existente) | https://github.com/theYahia/asaas-mcp | MIT | cbf2b19d12d2df4765749a48d7ee11ffe1df5c28 |

ASV Digital/Bravy e VVerner permanecem apenas como referências externas por seus termos e ausência de licença aberta de redistribuição. Ver [arsenal fiscal e licenças](../fiscal-brasil-agent/references/arsenal-e-licencas.md).
