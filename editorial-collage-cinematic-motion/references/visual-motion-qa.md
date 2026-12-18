# Visual Motion QA — evidência, não impressão

## Matriz mínima de inspeção

Testar no navegador real, quando disponível:

| Viewport | Objetivo |
|---|---|
| 1440px ou maior | composição desktop e movimento completo |
| 1024px | adaptação de layout e enquadramento |
| 768px | tablet e mudança de composição |
| 390px e 375px | mobile real, crop, tipografia e pinning |
| 320px | largura estreita e conteúdo essencial |

Não declarar viewport como testado sem abrir a página nessa largura.

## Estados de cada cena

Capturar e inspecionar:
- antes do movimento;
- início do push-in;
- meio da aproximação;
- preenchimento total do viewport/campo tonal;
- início do pull-back;
- revelação do espaço negativo;
- estado final e transição para a cena seguinte;
- os mesmos pontos ao rolar para trás;
- versão com `prefers-reduced-motion`;
- versão sem animação/JavaScript, quando aplicável.

Um screenshot do hero não comprova uma cena scroll-driven.

## Rubrica visual

Dar nota de 0 a 5 e registrar evidência:
1. Conceito e relação com a marca/público.
2. Força da composição estática.
3. Clareza do protagonista e hierarquia.
4. Qualidade dos recortes e integração tonal.
5. Profundidade real entre planos.
6. Continuidade de câmera e reenquadramento.
7. Qualidade do campo de cor e do espaço negativo.
8. Integração da tipografia.
9. Continuidade entre capítulos.
10. Adaptação mobile.
11. Leitura com movimento reduzido.
12. Performance e estabilidade.

Qualquer item central abaixo de 4 exige correção antes da aprovação.

## Verificação funcional e técnica

- Scroll para baixo e para cima, inclusive com movimentos rápidos.
- Resize durante e depois de uma cena fixada.
- Carregamento lento de imagem e fonte; confirmar refresh das medidas.
- Navegação por âncora, teclado, foco e touch.
- Menu, CTA, formulários e links continuam funcionais.
- Sem erros de console, requests de mídia quebrados ou triggers duplicados.
- Sem layout shift perceptível quando as imagens carregam.
- Confirmar cleanup de timelines e listeners após navegação/desmontagem.
- Confirmar que a cena não impede o usuário de alcançar conteúdo ou sair do capítulo.
- Verificar contraste do texto em todos os estados intermediários.

## Performance e fallback

- Não atrasar a imagem principal/LCP por animação, preloader ou JavaScript não essencial.
- Lazy-load de mídia abaixo da dobra e de cenas secundárias.
- Definir dimensões explícitas e servir formatos modernos adequados.
- Limitar planos simultâneos e filtros caros.
- Medir em dispositivo móvel representativo; não assumir que desktop rápido prova mobile fluido.
- Fallback estático deve preservar imagem, mensagem, navegação e CTA.
- `prefers-reduced-motion` deve evitar scrub, pinning desconfortável e smooth-scroll forçado, sem remover conteúdo.
- Não declarar 60fps, Core Web Vitals ou acessibilidade aprovados sem medição.

## Parecer

O relatório final deve separar:
- **Testado e aprovado:** com viewport, estado e evidência.
- **Testado e reprovado:** problema observado e correção necessária.
- **Não testado:** ferramenta ou ambiente indisponível.
- **Não aplicável:** justificativa objetiva.

Não confundir build aprovado com QA visual aprovado. Não chamar uma cena de cinematográfica/premium se o movimento foi apenas inferido pelo código e não observado no navegador.
