# Arquitetura de prompts fotográficos

## 1. Ordem recomendada

1. Tipo de imagem e intenção.
2. Sujeito e ação.
3. Ambiente e contexto.
4. Composição e posições espaciais.
5. Luz e sombras.
6. Câmera, ponto de vista e foco.
7. Materiais e comportamento físico.
8. Estética, cor e acabamento.
9. Restrições essenciais.

A ordem pode variar para responder a uma ferramenta, mas não omitir dimensões importantes.

## 2. Estrutura de prompt mestre

```text
Create one [photographic genre] image for [purpose].

SUBJECT / EVENT:
[who or what is present, what is happening, gesture and emotional intent]

SCENE:
[location, time, atmosphere, relevant environmental details]

COMPOSITION:
[camera-to-subject relationship, subject placement, foreground/midground/background, negative space, crop]

LIGHT:
[source, direction, size/quality, contrast, fill, color temperature, shadow behavior]

CAMERA:
[height, angle, distance, focal length/look, depth of field, focus plane]

MATERIAL / REALISM:
[skin, hair, fabric, product, surface, reflections, motion and physical behavior]

AESTHETIC:
[one dominant genre/style, palette, tonal treatment, medium]

CONSTRAINTS:
[identity/reference roles, brand/product fidelity, exclusions that matter]
```

## 3. Regras de concisão

- Preferir detalhes visuais observáveis a adjetivos vagos.
- Não repetir a mesma instrução em cinco formas.
- Não adicionar especificações técnicas sem propósito.
- Não usar dezenas de negativos genéricos.
- Dizer o que deve existir e onde, não apenas o que evitar.
- Manter uma ideia principal por imagem.
- Texto sobreposto: curto e exato; se a grafia for crítica, produzir imagem limpa e aplicar texto em ferramenta de design.

## 4. Adaptação por plataforma

A sintaxe depende do gerador e muda ao longo do tempo. Consultar documentação atual quando o usuário pedir parâmetros específicos. Na ausência de confirmação, usar linguagem natural e não inventar flags.

- Google Flow / Nano Banana: instruções descritivas, relações espaciais explícitas, papel de cada imagem de referência e continuidade.
- OpenAI ImageGen: descrição integrada, hierarquia e composição claras.
- Midjourney: parâmetros e flags apenas quando solicitados e suportados.
- Flux/Stable Diffusion: negativos, pesos, modelos e LoRAs apenas se o fluxo informado os suportar.

## 5. Prompt para conjunto de imagens

Antes de escrever, criar uma matriz interna:
- função de cada imagem;
- plano;
- ângulo;
- posição do sujeito;
- ambiente;
- tipo de luz;
- ação;
- copy/área negativa;
- elemento de continuidade.

Verificar repetição de poses, enquadramentos e luz. A campanha deve parecer fotografada pela mesma direção criativa, não gerada por um único molde.

## 6. Iteração

Pedir/observar o resultado e diagnosticar:
- composição;
- sujeito/identidade;
- luz;
- câmera;
- realismo;
- tipografia;
- coerência de série.

Alterar uma ou duas dimensões por rodada. Não descartar escolhas aprovadas sem motivo.
