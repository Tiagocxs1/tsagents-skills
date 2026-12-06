# Gate de esboço navegável e apresentação comercial

## Objetivo e posição no workflow

O esboço comercial é um MVP visual navegável para validar direção, proposta e entendimento do cliente antes do investimento no site completo. Ele deve ocorrer **depois** de briefing normalizado (Etapa 0), reconhecimento técnico (Etapa 1), pesquisa/posicionamento (Etapa 2), arquitetura inicial (Etapa 3), direção visual/ativos mínimos (Etapa 4) e composição/storyboard (Etapa 5), e **antes** da arquitetura detalhada e implementação completa (Etapa 6 em diante).

Não antecipar produção editorial em massa, integrações complexas, CMS final, automações, SEO aprofundado, funcionalidades secundárias ou auditorias extensas antes da aprovação do esboço.

## Escopo mínimo do esboço

Entregar uma experiência real, navegável e responsiva que permita ao cliente compreender a proposta:
- Home/landing principal e, no máximo, 1–2 rotas essenciais quando necessárias para demonstrar a jornada.
- Identidade oficial e assets fornecidos; preservar logos existentes. Não criar logo substituto quando há arquivo oficial.
- Mensagem principal, serviços/produtos prioritários, prova factual disponível, navegação essencial e CTA primário.
- Conteúdo provisório claramente marcado quando depender de validação. Não inventar clientes, resultados, certificações, preços, depoimentos ou dados.
- Versões mobile e desktop.
- Barra única de apresentação do projeto, com painel expansível/modal acessível. Não espalhar múltiplos botões concorrentes na barra.
- A barra pode exibir nome do projeto/cliente, resumo, fase, escopo apresentado, próximos passos e canais de contato autorizados.
- Preço/condições comerciais são campos configuráveis e privados por padrão. Só exibir valor quando houver aprovação explícita do responsável.
- Pagamento é opcional e oculto por padrão. Só renderizar CTA de pagamento quando houver URL de checkout válida, valor/escopo aprovado e autorização. Nunca inventar URL, criar cobrança ou iniciar pagamento no esboço.
- Um CTA principal consistente (ex.: “Ver apresentação do projeto”); os canais de contato ficam dentro do painel.

## Controle de custo

Limitar o esboço a um orçamento de esforço previamente registrado. Preferir stack e componentes já existentes, hospedagem free disponível e assets já existentes. Não comprar domínio, plano, créditos, plugins ou serviços. Não iniciar geração de conteúdo em massa nem chamadas pagas. Se o ambiente gratuito tiver limites, registrar e propor alternativa gratuita.

Aprovação do esboço não equivale a aprovação de publicação do site final, compra, contrato, cobrança ou alteração de DNS.

## Preview isolado

- Usar branch exclusiva e preview URL fornecida pelo provedor já conectado (ex.: GitHub Pages, Cloudflare Pages ou Vercel em plano gratuito, conforme elegibilidade e configuração existente).
- Preferir subdomínio de preview por projeto quando já houver wildcard/roteamento seguro configurado. Não criar/alterar DNS sem autorização.
- Proteger previews com mecanismo compatível com dados e conteúdo do cliente. Não publicar dados pessoais, credenciais, rascunhos confidenciais ou informação não aprovada em preview público.
- Adicionar no topo/rodapé um aviso discreto “Esboço para avaliação — não é o site final” quando o preview for acessível externamente.
- Não substituir a produção nem apontar domínio oficial para o preview.
- Registrar branch, commit, URL de preview, expiração/limpeza, ambiente, responsável e limitações.

## QA mínimo antes de notificar

Executar somente o necessário para uma apresentação confiável:
1. Build/preview inicia e rotas essenciais respondem.
2. Desktop e mobile: navegação, layout, overflow, legibilidade e imagens.
3. Links e CTA; formulários em modo seguro/sandbox, sem enviar dados reais.
4. Acessibilidade básica: teclado, foco visível, nomes acessíveis, contraste e redução de movimento.
5. Verificar que preço e pagamento permanecem ocultos quando não configurados.
6. Confirmar aviso de esboço e ausência de secrets/PII.
7. Capturar screenshot desktop e mobile e guardar evidências privadas.
8. Registrar limitações; não chamar de aprovado o que não foi testado.

Não executar scanners públicos contra preview confidencial sem autorização. Auditorias completas ficam para as etapas pós-aprovação.

## Apresentação e aprovação

A apresentação deve explicar: objetivo, público, direção visual, páginas/funcionalidades demonstradas, o que está incluído/excluído e decisões que o cliente precisa validar. Oferecer feedback em linguagem simples. Não tratar visualização/abertura do link como aceite.

Estados recomendados:
- `draft`: em construção;
- `preview_ready`: QA mínimo passou e link disponível;
- `feedback_requested`: aguardando comentários;
- `changes_requested`: ajustes solicitados;
- `approved`: aprovação explícita registrada por ator autorizado;
- `rejected`: não aprovado/encerrado.

Guardar autor, timestamp, versão/commit e texto do aceite ou feedback. Aprovação do cliente não concede permissão para deploy final se a autorização de publicação estiver separada.

## Notificações de preview pronto

Quando mudar para `preview_ready`, emitir um único evento idempotente `website.preview_ready` para o proprietário interno. Reutilizar o Notification Center e os adaptadores já existentes no painel TS Digitais:
- notificação interna no painel;
- Telegram do proprietário, se a integração estiver conectada e habilitada;
- e-mail para o endereço interno configurado/confirmado nas preferências.

O endereço informado para o proprietário neste fluxo é `tiagocxs.tdb@gmail.com`; validar configuração/entrega antes de afirmar que o e-mail está ativo. Nunca enviar alertas internos para o cliente. Não duplicar bots, tokens, SMTP, tabelas ou pipelines. Aplicar deduplicação por projeto + commit + evento, retries com limite, registro de falhas e link de fallback para o painel.

Mensagem mínima: cliente/projeto, link de preview, branch/commit, status dos testes, screenshot/evidência, pendências e ações solicitadas. Não incluir segredos nem dados pessoais desnecessários.

## Pós-aprovação

Só após aprovação explícita:
1. Congelar o escopo aprovado e registrar decisões.
2. Atualizar backlog e estimativa.
3. Executar Etapas 6–13: arquitetura, conteúdo, implementação completa, segurança, SEO, testes e revisão humana.
4. Reutilizar o preview como staging quando apropriado; nunca promovê-lo automaticamente.
5. Solicitar autorização separada para produção, DNS, cobrança ou integrações externas.
6. Rodar o ciclo completo de auditoria → correção → reteste → evidência antes do lançamento.

## Critérios de conclusão do gate

- Preview funcional e isolado, link verificável.
- Barra única de apresentação com CTA primário.
- Valor/pagamento ocultos por padrão.
- QA mínimo executado com evidências desktop/mobile.
- Estado e versão registrados.
- Notificação interna disparada e confirmada nos canais disponíveis; falhas explicitadas.
- Aprovação/feedback aguardando decisão, sem avançar automaticamente para build completo.

## Integração com a Central TS Digitais

Depois de publicar o preview isolado e concluir o QA mínimo, o agente autenticado como superadministrador pode registrar o evento pela API da Central:

`POST /api/website-previews/ready`

Payload esperado:

```json
{
  "clientId": "ID do projeto na Central",
  "clientName": "Nome do cliente/projeto",
  "previewUrl": "https://preview-do-projeto.workers.dev",
  "branch": "feat/nome-do-esboco",
  "commit": "SHA completo de 40 caracteres",
  "qaPassed": true
}
```

A API valida o papel superadministrador, o projeto, HTTPS, domínio de preview permitido, branch, SHA e a confirmação explícita do QA. O evento usa a chave idempotente `website.preview_ready:{clientId}:{commit}` e registra notificação no painel; também tenta Telegram quando o bot global está conectado e e-mail quando Resend e as preferências do usuário permitem. A resposta da API confirma o registro do evento, não garante entrega em todos os canais.

**Não chamar este endpoint** se o preview não estiver acessível, se o QA não tiver sido executado ou se houver pendências bloqueadoras. O endpoint não cria preview, não aplica migration, não faz merge e não publica em produção.
