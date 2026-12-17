---
name: website-reconstruction-cloner
description: Inspeciona e reconstrói websites autorizados em código funcional e responsivo, usando Playwright para medir estrutura, estilos, assets e interações e comparar o resultado com a origem. Use para migração de sites próprios, recuperação de código perdido, reconstrução com autorização ou análise de referências visuais.
---

# Website Reconstruction Cloner

Reconstrua uma experiência web a partir de evidências do site de origem. O resultado deve ser código editável, responsivo, acessível e funcional — nunca apenas uma captura de tela, iframe ou cópia de bundles de produção.

**Princípio central:** medir antes de implementar, separar fatos observados de suposições e validar a reconstrução em viewports e estados equivalentes.

## Quando ativar

- Migrar um site que pertence ao usuário ou ao cliente.
- Recuperar um site cuja fonte original foi perdida, com autorização do proprietário.
- Reimplementar páginas de um site autorizado em outra stack.
- Analisar uma página de referência e criar uma implementação original inspirada em sua estrutura geral.
- Reproduzir uma interface para estudo em ambiente privado, sem republicar marcas, textos ou assets de terceiros.

Não tratar "copiar qualquer site" como autorização automática para reproduzir conteúdo protegido.

## 1. Direitos, autorização e limites

Antes de baixar assets ou reproduzir conteúdo, classifique a tarefa:

1. **Site próprio ou autorização confirmada:** pode-se reconstruir as páginas e reutilizar textos/assets apenas dentro do escopo autorizado.
2. **Site de referência sem autorização de reprodução:** pode-se estudar padrões gerais de navegação, hierarquia, layout, comportamento e responsividade; criar uma implementação original, com marca, copy, imagens, ícones e conteúdo próprios ou licenciados.
3. **Direitos incertos:** limitar a tarefa a uma auditoria e um design brief. Não baixar/republicar assets, copiar textos extensos ou publicar uma réplica até a autorização ser esclarecida.

Nunca:
- criar páginas de phishing, login falso, impersonação ou interfaces destinadas a enganar visitantes;
- contornar autenticação, paywalls, CAPTCHA, bloqueios anti-bot, rate limits, controles de acesso ou medidas técnicas de proteção;
- copiar tokens, cookies, credenciais, dados pessoais, conteúdo privado ou dados de outros usuários;
- reutilizar logotipos, fotografias, fontes pagas, ilustrações, vídeos, depoimentos ou textos proprietários sem direito de uso;
- ignorar termos aplicáveis ou alegar que a presença de um URL público concede direito de republicação.

O arquivo robots.txt deve ser consultado e as regras aplicáveis respeitadas. O Robots Exclusion Protocol é uma convenção para crawlers, não uma autorização legal de acesso ou reprodução. Em caso de conflito entre escopo do usuário e bloqueios do site, interromper a coleta e reportar.

## 2. Pré-requisitos e capacidade real do executor

A reconstrução completa exige:
- um navegador automatizado real, preferencialmente Playwright com Chromium;
- capacidade de ler DOM, estilos computados, fontes, imagens, SVG, vídeos e estados interativos;
- um workspace de código isolado;
- acesso de escrita ao repositório GitHub de destino, quando o usuário pedir que o resultado seja entregue no GitHub;
- ferramentas de comparação visual ou screenshots equivalentes.

Playwright é open-source e pode ser instalado em Node.js. Consulte [runner-and-cost-options.md](references/runner-and-cost-options.md) antes de escolher onde executá-lo.

**Não simule capacidades ausentes.** Se o runtime atual não tem navegador/Playwright, workspace ou escrita GitHub, não diga que inspecionou, clonou, compilou ou publicou. Entregue o plano de inspeção e identifique o executor que falta. Screenshots fornecidas pelo usuário permitem análise visual, mas não substituem a medição do DOM e dos estados.

## 3. Escopo e proteção da origem

Normalize e valide o URL antes de navegar:
- aceitar somente HTTP/HTTPS; preferir HTTPS;
- rejeitar credenciais embutidas no URL;
- bloquear localhost, nomes .local/.internal, IPs privados, loopback, link-local, multicast, endereços de metadata de nuvem e IPv6 equivalentes;
- validar DNS e destino de cada redirect; não permitir que um hostname público redirecione para uma rede privada;
- limitar redirects, tempo de resposta, tamanho de resposta, tipos de arquivo e número de páginas;
- restringir o crawler ao mesmo origin por padrão; domínios adicionais precisam estar no escopo autorizado.

Limites conservadores padrão:
- até 20 páginas por execução;
- profundidade de descoberta até 4;
- uma navegação por vez por origem, com intervalo respeitoso (pelo menos 1 segundo entre requisições não cacheadas);
- timeout de navegação configurável e limite de tamanho por asset;
- não visitar rotas de autenticação, checkout, ações irreversíveis, busca infinita, formulários de envio ou áreas privadas sem necessidade e autorização explícita.

Não enviar formulários, não comprar, não criar contas, não alterar dados, não enviar mensagens e não acionar ações irreversíveis na origem. Para inspeção visual, menus e accordions podem ser abertos; ações que alterem estado externo ficam fora do escopo.

## 4. Fluxo de execução

### Fase A — Brief e mapa de páginas

Registre:
- URL inicial e origem;
- autorização e finalidade;
- páginas/rotas incluídas e excluídas;
- limite de páginas;
- stack de destino (preferir a stack já existente);
- interações que precisam ser preservadas;
- assets que podem ser reutilizados;
- destino GitHub e branch, quando aplicável.

Descubra páginas a partir de sitemap.xml e links de navegação da mesma origem. Normalize URLs removendo parâmetros de tracking e fragmentos irrelevantes, sem descartar estados que representem conteúdo distinto. Apresente o mapa de rotas antes de ampliar um escopo grande.

### Fase B — Inspeção com evidências

Para cada página aprovada:
1. Abrir no navegador real em desktop, tablet e telefone.
2. Esperar o carregamento, fontes e mídia; rolar a página para ativar lazy loading e cenas reveladas por scroll.
3. Capturar screenshots da página inteira e de seções importantes, identificadas por URL, viewport, posição de scroll e estado.
4. Registrar seção, ordem, container, max-width, gutters, colunas, alinhamentos, camadas sticky/fixed, espaçamento e hierarquia tipográfica.
5. Medir valores reais via DOM e getComputedStyle, incluindo dimensões, posição, cores, fundos, bordas, radius, shadows, gaps, transforms, transitions e breakpoints.
6. Inspecionar comportamento com scroll, click, hover, teclado e foco. Registrar gatilho → resultado, não somente a aparência inicial.
7. Inventariar assets carregados: currentSrc, srcset, dimensões, object-fit, object-position, alt, backgrounds CSS, SVGs, vídeos, posters e fontes/weights.
8. Guardar URL de origem, licença/atribuição conhecida e destino local de cada asset reutilizado.

Nunca deduzir valores exatos olhando somente um screenshot. Não inventar estados ou conteúdo que não foram observados.

### Fase C — Especificação rastreável

Produza um brief técnico por rota:
- estrutura das seções e componentes compartilhados;
- tokens de design (cores, tipografia, spacing, breakpoints);
- conteúdo e origem dos dados;
- assets e seus direitos;
- interações e estados;
- diferenças por viewport;
- evidências disponíveis e lacunas.

Cada requisito de fidelidade deve apontar para uma observação, medição ou screenshot. Separe requisitos confirmados, hipóteses e itens não observados.

### Fase D — Reconstrução

- Detectar a stack existente e respeitá-la; não converter para Next.js automaticamente.
- Implementar componentes semânticos, reutilizáveis e editáveis.
- Usar conteúdo e assets reais somente quando autorizados. Caso contrário, criar conteúdo original e assets substitutos licenciados.
- Recriar estados interativos observados; todo controle visível deve fazer o que promete.
- Preservar navegação local para rotas incluídas e links externos para destinos fora do escopo.
- Formulários que não tenham backend autorizado devem ser apresentados como demonstração, nunca fingir envio real.
- Não copiar bundles minificados nem depender de hotlink para assets de produção como solução final.
- Evitar bibliotecas pagas quando uma implementação gratuita, estável e adequada estiver disponível.

### Fase E — QA e correção

Comparar origem e reconstrução no mesmo viewport, rota, posição de scroll e estado. Corrigir nesta ordem:
1. seções ausentes, geometria, largura e alinhamento;
2. tipografia, wrapping e altura;
3. assets, recorte, sobreposição e contraste;
4. espaçamento, bordas, sombras, motion e microdetalhes.

Validar no mínimo 390px, 768px e 1440px; incluir 320px quando o público exigir telas estreitas e um viewport largo para detectar max-width incorreto. Verificar também:
- navegação entre rotas;
- menu mobile, links, tabs, accordions e carrosséis;
- estados hover, focus, active, disabled e loading;
- teclado, foco visível, labels e controles acessíveis;
- overflow horizontal, imagens/fontes ausentes e erros de runtime;
- build/testes do projeto e regressões em páginas existentes.

Pontuação de pixel diff só pode ser informada quando uma ferramenta foi realmente executada com imagens equivalentes. Não prometer 95%, 99% ou "pixel-perfect" por inspeção subjetiva.

### Fase F — GitHub e entrega

Quando houver autorização e conexão GitHub com permissões suficientes:
- trabalhar no repositório e branch indicados;
- revisar a diff completa;
- executar testes e build;
- commit/push e deploy somente conforme autorização existente;
- nunca apagar dados ou arquivos preexistentes para abrir espaço à reconstrução;
- confirmar build, deploy e URL acessível antes de declarar publicação.

Entregar:
- mapa origem → rota local;
- stack e estrutura de componentes;
- lista de assets reutilizados e direitos/atribuições;
- screenshots comparativas por viewport;
- testes executados e seus resultados;
- limitações, estados não reproduzidos e itens pendentes;
- commit e status do deploy, quando aplicável.

## 5. Referências

- [Extraction and QA](references/extraction-and-qa.md): técnicas de coleta, medição e comparação.
- [Runner and cost options](references/runner-and-cost-options.md): instalação, ambiente local e limites de serviços remotos.
- [AI Website Cloner Template](https://github.com/JCodesMore/ai-website-cloner-template): workflow portable com skill canônica; licença MIT.
- [AI Site Cloner](https://github.com/Mahanaicoach/ai-site-cloner): extração medida com Playwright e QA por pixel diff; licença MIT.
- [GITVERSE](https://github.com/GraeLefix/GITVERSE): análise de código e geração de prompts de reconstrução; licença MIT, não é crawler visual por URL.

Os projetos externos são referências independentes. Não assumir que seus resultados, dependências, compatibilidade ou licenças de assets de terceiros são transferidos para o projeto de destino.
