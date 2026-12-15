# Adapter — Google Flow / Nano Banana 2.1

Use quando o usuário selecionar explicitamente Google Flow com Nano Banana 2.1. Este adapter trata a geometria de panoramas e a preparação de pares de slides 4:5.

## Geometria primeiro

Cada slide final tem proporção 4:5 (por exemplo, 1080 × 1350 px).

### Uma imagem de origem = dois slides adjacentes

- Solicitar uma única imagem horizontal 16:9.
- Conferir as dimensões raster reais após o download.
- Fazer primeiro um crop central proporcional para a proporção 8:5 (duas telas 4:5 lado a lado), sem deformar.
- Dividir o master normalizado exatamente ao meio; cada metade resulta em um slide 4:5.
- Reservar uma área de copy independente em cada metade. Nenhum texto ou elemento indispensável deve atravessar a emenda central.
- A origem inteira deve ser uma única composição e uma única cena contínua. Não criar duas fotos, dois layouts independentes, uma colagem ou uma divisória visual.
- Não desenhar bordas, gutters, guias, linhas, molduras, painéis, barras ou áreas vazias na posição da emenda. O corredor sem copy continua preenchido pela mesma cena.
- O fatiador deve calcular o crop com base nas dimensões reais do arquivo; não fixar pixels removidos sem inspecionar a origem.

Uma imagem 9:16 é vertical e serve para um único slide ou Story. Ela não tem geometria para dois slides 4:5 lado a lado.

### Campanha de oito slides = quatro origens

Gerar quatro imagens 16:9 independentes, uma por prompt:
- par 1 → slides 1–2;
- par 2 → slides 3–4;
- par 3 → slides 5–6;
- par 4 → slides 7–8.

As quatro origens pertencem a uma única direção de arte. Manter linguagem visual, tratamento, iluminação, paleta aprovada e sistema tipográfico consistentes. Variar assunto, ação, cena, plano e enquadramento, não a identidade da campanha.

## Configuração da interface

1. Abrir https://labs.google/fx/tools/flow.
2. Usar a caixa padrão de prompt quando for necessário escolher o modelo manualmente.
3. Selecionar Nano Banana 2.1, modo Imagem, proporção horizontal 16:9 e uma saída por prompt.
4. Conferir os controles disponíveis e a documentação atual antes de gerar.
5. Não presumir que proporções não exibidas na interface sejam aceitas.

Documentação:
- https://support.google.com/flow/answer/16729550
- https://support.google.com/flow/answer/16352836
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1

## Referências persistentes

Quando houver várias gerações:
1. gerar o primeiro par como piloto;
2. revisar composição, cena, copy, legibilidade, realismo e emenda;
3. guardar o master aprovado no projeto privado;
4. anexar o mesmo master às gerações seguintes e explicar exatamente o que ele controla;
5. usar uma referência MASTER privada e aprovada para cada pessoa/personagem recorrente;
6. não encadear a última geração como nova referência;
7. se a interface não aceitar os assets necessários, informar a limitação antes de produzir o lote.

A identidade e as referências de marca devem vir exclusivamente do contexto privado do projeto em execução. Não trazer paletas, logotipos, pessoas, cenas ou campanhas de outro cliente.

## Copy e direção gráfica

- **Hybrid/editable:** padrão quando texto exato, precisão da marca ou legibilidade importarem. Gerar a fotografia e concluir a arte em camadas editáveis.
- **Native text/ad:** usar quando o usuário pedir expressamente a copy dentro do Flow ou quando o piloto comprovar legibilidade confiável.
- **Image-only:** somente para fotografia-base ou asset sem texto.

Definir a tipografia como sistema: família, peso real, hierarquia, escala, quebras, espaçamento, cores aprovadas e zonas seguras. Manter contraste suficiente entre texto e fundo. Aplicar o logotipo original posteriormente a partir do asset aprovado; nunca pedir ao modelo para redesenhá-lo.

## Limites e QA

O corte raster é determinístico; a continuidade produzida pelo modelo não é. Após gerar:
1. inspecionar a imagem 16:9 completa;
2. executar `vector-studio/slice_panorama.py` em modo `cover`;
3. inspecionar cada slide isoladamente;
4. ampliar e revisar a emenda central;
5. conferir copy, acentos, logo, produto/objeto e margens;
6. registrar separadamente QA matemático e revisão visual.

Use somente repositórios ou workspaces privados para imagens de clientes, arquivos de origem, prompts específicos, masters e resultados. Não executar trabalhos de cliente neste repositório público.