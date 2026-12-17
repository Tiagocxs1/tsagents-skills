# TS Agents Skills

Biblioteca pública de skills reutilizáveis para agentes de IA. Cada skill deve ter seu próprio diretório e um arquivo `SKILL.md`; referências, templates, scripts e testes só devem acompanhar a skill quando forem genéricos e reutilizáveis.

## Limite deste repositório

Este repositório é uma biblioteca de conhecimento reutilizável, não um espaço de trabalho de clientes ou projetos.

**Pode permanecer aqui:**
- instruções gerais de skills;
- referências a documentação e fontes públicas;
- templates neutros, sem dados reais;
- scripts e testes genéricos necessários às skills;
- exemplos sintéticos, identificados como fictícios.

**Não pode ser publicado aqui:**
- briefing, Brand Profile, estratégia, calendário editorial ou dados operacionais de clientes;
- posts, campanhas, prompts de produção ou quaisquer entregáveis criados para uma marca ou cliente;
- imagens, vídeos, artes, screenshots, exports ou arquivos gerados em trabalhos reais;
- dados comerciais, financeiros, fiscais, cadastrais, contratos, contatos, logs ou configurações de sistemas;
- requests, resultados de execução, relatórios temporários ou arquivos de projeto.

Briefings, fontes privadas e resultados de execução devem ficar no repositório privado do projeto correspondente ou em outro espaço privado autorizado. Uma skill pública pode explicar **como** executar o trabalho, mas nunca deve conter o trabalho real nem dados usados para produzi-lo. Não anexar outputs a GitHub Actions artifacts, releases, Pages, caches ou issues/PRs deste repositório.

## Revisão antes de cada commit

1. Revise o diff completo, não apenas os nomes dos arquivos.
2. Verifique nomes de clientes, domínios, marcas, pessoas, identificadores, URLs privadas, dados fiscais/financeiros e configurações de integrações.
3. Confirme que JSONs são exemplos sintéticos e que imagens/arquivos não são entregáveis reais.
4. Não use este repositório como destino padrão para salvar resultados de ferramentas ou agentes.
5. Em caso de dúvida, mantenha o material fora do repositório público e use o espaço privado do projeto.

A exclusão de um arquivo da versão atual não apaga automaticamente suas versões anteriores do histórico Git.

## Skills adicionadas

- [Website Reconstruction Cloner](./website-reconstruction-cloner/SKILL.md) — reconstrução autorizada de sites com Playwright, medição de CSS/DOM, inventário de assets, responsividade, comparação visual e opções de execução gratuitas. Consulte também [Extraction and QA](./website-reconstruction-cloner/references/extraction-and-qa.md) e [Runner and Cost Options](./website-reconstruction-cloner/references/runner-and-cost-options.md).
- [TS Photography Director](./ts-photography-director/SKILL.md) — direção fotográfica, composição, iluminação, câmera, fotografia espontânea, análise de referências e engenharia de prompts. Consulte o [guia de referências](./ts-photography-director/references/sources-and-attribution.md) e os módulos especializados em `references/`.
