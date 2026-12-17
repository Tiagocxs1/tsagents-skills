---
name: copy-transcreation-br
description: >
  Crie, reescreva, localize e transcrie copy em português brasileiro para anúncios,
  posts, landing pages, notificações push, e-mails e roteiros, com variações nacionais,
  regionais, estaduais e hiperlocais. Use quando houver pedido de sotaque escrito,
  regionalismo, adaptação por estado/cidade, voz local ou versões regionais de campanha.
metadata:
  version: 1.1.0
  language: pt-BR
  scope: Brazil
---

# Copy & Transcreation BR

## Princípio

**Preserve a promessa da marca; recrie a forma como a audiência local reconhece, entende e responde à mensagem.** Transcriação não é trocar palavras nacionais por gírias. É adaptar intenção, ritmo, referência, pronome, formalidade e escolha lexical com evidência, sem caricaturar pessoas nem alterar fatos da oferta.

## Escopo e integração

- Copy comercial geral: usar CopyMaster em upstream/copymaster/copymaster/SKILL.md como base de briefing, consciência, desejo, oferta, voz e formato.
- Tráfego frio, presell, advertorial e VSL de resposta direta: manter copy-thief/SKILL.md como especialista; não ativar duas skills completas de copy para a mesma entrega.
- Social orgânico: social-content-system/SKILL.md continua responsável por estratégia, pauta e formato; esta skill só acrescenta a camada regional.
- Tradução e QA linguístico: usar upstream/marketing-skills-kostja/skills/content/translation/SKILL.md. Para escopo técnico e rollout de locais, usar a skill localization-strategy do mesmo submódulo.
- Transcreation / Localization Brief do PM Claude Skills são referências metodológicas para intenção, opções criativas, back-translation e matriz traduzir/adaptar/reconstruir. Não importar o catálogo completo.
- Humanização de PT-BR: usar upstream/humanizer-pt-br/SKILL.md. O humanizer genérico existente permanece para inglês/outros idiomas.
- Os nove padrões de hook estão consolidados em references/hook-patterns.md; não ativar uma segunda skill autônoma de hooks.
- A revisão crítica deve aproveitar o Copy Squad existente. Não copiar o repositório Copy Logic Peer Review, cuja licença não foi identificada no repositório consultado.
- Para lifestyle, cenas, sazonalidade, ambientes e contexto cultural, complementar com `../global-cultural-intelligence/SKILL.md` e `../global-cultural-intelligence/references/brazil-cultural-atlas.md`. Essa camada não substitui evidência linguística nem autoriza inferir sotaque por geografia.

## Entradas

Recupere do briefing, conversa e documentos da marca:
1. Produto/serviço, público, desejo/problema, oferta, condições e ação pretendida.
2. Promessa, claims autorizados, provas, diferenciais, objeções e limites.
3. Voz da marca, palavras preferidas/proibidas, grau de formalidade e exemplos aprovados.
4. Canal, formato, limite de caracteres, placement e destino do CTA.
5. Geografia real da audiência: Brasil, região, estado, cidade/bairro e se o público é local, migrante ou nacional.
6. Intensidade solicitada (1, 2 ou 3).

Não pergunte de novo o que já existe nos arquivos, no briefing ou na conversa. Se faltar dado essencial à verdade da oferta, pergunte apenas o necessário ou use placeholder. Se não houver base linguística para hiperlocalidade, mantenha neutralidade e sinalize a limitação.

## Fluxo obrigatório

### 1. Diagnóstico VOC e consciência
- Faça o diagnóstico de CopyMaster: desejo dominante, problema percebido, estágio de consciência, sofisticação, objeções, mecanismo/benefício, oferta e evidências.
- Leia VOC (voice of customer) de entrevistas, comentários, mensagens autorizadas, avaliações verificáveis e perguntas reais. Priorize frases literais.
- Não invente gírias, depoimentos, dados, objeções, comportamento ou supostas frases locais.
- Identifique a função da peça: atrair, esclarecer, provar, converter, reter ou reativar.
- Se oferta ou prova forem insuficientes, sinalize o gargalo. Copy não corrige oferta fraca com exagero verbal.

### 2. Hook
- Consultar references/hook-patterns.md.
- Gerar 3–5 opções em padrões distintos, adequadas ao canal e à consciência; rotular e recomendar uma.
- Usar VOC literal quando houver. Hook com número exige fonte; sem fonte, substituir por benefício ou observação qualitativa.
- O hook promete apenas o que o corpo entrega. Não usar curiosidade vazia, falsa surpresa ou falsa confissão.
- Em e-mail, avaliar assunto + preheader; em vídeo, fala + texto na tela nos primeiros segundos; em landing page, headline acima da dobra.

### 3. Referência regional
Carregar **um único arquivo estadual por tarefa**, escolhido em references/README.md. Para campanhas nacionais, consultar references/voice-levels.md e references/research-sources.md. Diferenciar capital, região metropolitana, interior, litoral, serra e comunidades locais. Um estado não equivale a uma comunidade linguística homogênea.

Quando lifestyle ou cultura também forem relevantes, consultar o Atlas Brasil da skill Global Cultural Intelligence e escolher o território mais específico que as fontes permitirem. Separar fatos documentados, observações atuais e hipóteses criativas.

### 4. Intensidade

| Nível | Aplicação | Regra linguística | Limite |
|---|---|---|---|
| **Nível 1 — Neutro/Nacional** | Audiência de vários estados ou praça não confirmada | Português brasileiro corrente; você ou sujeito omitido; sem gíria local | Não transformar neutralidade em burocratês |
| **Nível 2 — Sotaque leve/identificação sutil** | Público estadual/cidade com referência confirmada | Cadência, conectivos, pronomes e até 1–2 marcas lexicais discretamente ajustados | Legível nacionalmente; sem grafia fonética |
| **Nível 3 — Hiperlocal/imersivo** | Bairro, cidade ou comunidade bem delimitada | Vocabulário, cenas, topônimos e construções comprovados naquela comunidade | Exige VOC recente ou fonte robusta e validação de falante da comunidade |

Se o usuário não indicar nível, usar 1 para campanha nacional e 2 para audiência estadual/cidade identificada. Nível 3 nunca é deduzido apenas pelo nome do estado.

**Pronome não é fantasia de sotaque.** Escolher entre você, tu com concordância de 3ª pessoa, tu com concordância canônica, forma reduzida cê (sobretudo em fala/UGC) ou sujeito nulo com base na praça, canal, intimidade e voz da marca. Não impor concordância canônica como selo de correção nem usar concordância popular como piada.

### 5. Transcriação
- Escrever para o formato e respeitar limites, leitura móvel, acessibilidade, promessa e CTA. Recontar caracteres/palavras após a adaptação e reposicionar o hook para continuar visível no espaço disponível.
- Adaptar formatos de data, separadores numéricos, unidades e convenções de endereço quando forem relevantes; preço, moeda, desconto e parcelamento só mudam com valor de mercado aprovado — nunca converter por câmbio presumido.
- Preservar marca, produto, valores, descontos, prazos, URLs, nomes, dados técnicos e condições aprovadas.
- Adaptar ritmo, exemplos e léxico para a mensagem soar originalmente escrita àquela audiência.
- Não inserir referência regional só para “provar” conhecimento. Uma marca local verdadeira e bem colocada é melhor que um parágrafo cheio de gírias.
- Quando o original vier de outra língua/cultura, declarar a intenção, explicar por que a literalidade falha, oferecer 2–3 rotas criativas, retrotradução e pontos a validar.
- Entregar uma versão principal e, quando solicitado, alternativas realmente diferentes.

### 6. Revisão crítica e humanização
Três gates independentes:
1. **Copy Chief / Copy Squad:** avaliar grande ideia, consciência, lead, especificidade, prova, oferta e CTA. Usar três lentes disponíveis: estratégia/consciência, leitor cético/objeções e headline/lead. Cada observação deve propor alteração concreta.
2. **Humanizer PT-BR:** remover padrões de IA, conectivos vazios, listas mecânicas, linguagem inflada, clichês e ritmo robótico, preservando fatos e voz.
3. **Compliance:** executar references/compliance-brasil.md e sinalizar claims pendentes.

Não alegar que chamou múltiplos agentes se o ambiente não oferecer execução paralela. Nesse caso, apresentar lentes de revisão, sem simular identidades humanas.

### 7. QA final
- Mesma promessa, produto, preço, condições e CTA em todas as versões.
- A variante regional não ficou caricata, incompreensível ou artificial.
- Pronomes e concordância combinam com praça, público, intimidade e canal.
- Expressões locais têm fonte ou VOC; dúvidas foram removidas ou marcadas.
- Hook, corpo e CTA formam uma conversa coerente.
- Claims factuais têm fonte ou aprovação.
- Publicidade identificável e regras do canal respeitadas.
- Texto lido em voz alta (ou testado como fala em roteiros).
- Limites, links, variáveis e grafia conferidos.

## Segurança cultural

- Não imitar sotaque por grafia deformada, troca sistemática de letras ou escrita fonética.
- Não reduzir estados a memes, comida, festa, praia, futebol, música, religião, clima, imigração ou estereótipos de classe/raça.
- Não declarar expressão como universal; registrar localidade, grupo, geração, registro e atualidade, quando conhecidos.
- Não inferir raça, etnia, religião, classe, orientação política ou comportamento individual pela localização.
- Não usar gíria de comunidade sem compreender conotação, registro e risco de apropriação.
- Não infantilizar nem representar falantes como menos instruídos por usarem variantes populares.
- Não combinar marcadores contraditórios de praças diferentes.
- Em dúvida, usar português brasileiro corrente e explicar por que a intensidade regional foi reduzida.

## Entrega
Para uma copy: diagnóstico sucinto, nível/praça, hook/padrão, texto pronto, justificativa linguística e claims a confirmar.
Para várias praças: manter fatos e oferta idênticos, explicar as escolhas por praça e não inventar diferenças comerciais.
