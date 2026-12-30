# Florianópolis — execução 3DGS gratuita no Kaggle

## Objetivo

Este fluxo acrescenta reconstrução visual por Structure-from-Motion + 3D Gaussian Splatting ao pipeline geográfico/Blender já existente. O primeiro artefato é um modelo `.ply` com checkpoints e proveniência, não um vídeo final. A integração do splat com a trajetória geográfica/Blender vem depois de validar a reconstrução e o alinhamento espacial.

## Execução

1. Abra o notebook [florianopolis-kaggle-splatfacto.ipynb](notebooks/florianopolis-kaggle-splatfacto.ipynb) no GitHub.
2. No Kaggle, crie um Notebook e importe/carregue esse arquivo.
3. Em Settings, habilite Internet e selecione Accelerator → GPU T4x2 (ou outra GPU gratuita disponível). Não habilite serviços GCP/Cloud e não conecte faturamento.
4. Execute as células na ordem. O notebook valida CUDA e espaço em disco, descobre sequências próximas à rota, expande os IDs pela API de fotos da sequência (até 150 frames por página) respeitando o intervalo mínimo de 36,5 s entre consultas, e só treina se encontrar uma única sequência com pelo menos 12 imagens utilizáveis.
5. Baixe `florianopolis-3dgs-delivery.zip` pela aba Output antes de encerrar a sessão.

## Restrições de custo e segurança

- Orçamento máximo: R$ 0. O notebook não chama APIs pagas, não cria instâncias pagas e não configura faturamento.
- Kaggle GPU é quota gratuita limitada e sujeita a disponibilidade/fila. A documentação do Kaggle informa sessões de até 12 horas, 20 GB em `/kaggle/working` e T4x2 com duas GPUs de 16 GB em cada. A quota semanal pode mudar; confira a tela de quotas antes de iniciar.
- O notebook usa uma GPU por vez. Não pressupõe que Splatfacto distribua treino entre as duas T4.
- A sessão Kaggle é efêmera: baixe o ZIP/checkpoints antes de encerrar.

## Direitos das imagens

O coletor usa somente a API pública KartaView. A licença CC BY-SA 4.0 exige atribuição e compartilhamento sob termos compatíveis para adaptações. O notebook conserva IDs, sequência, contribuidores, data, links e atribuição. Não usar imagens do Google Maps/Street View nem capturas do Google Earth como dataset de reconstrução.

Se não houver uma sequência com sobreposição suficiente, interrompa. Não junte sequências desconexas de diferentes datas/câmeras para forçar SfM. Priorize solicitar ao município arquivos com licença explícita para uso derivado e comercial, quando aplicável.

## Critérios de sucesso

- CUDA detectada antes de instalar/treinar.
- Pelo menos 12 imagens baixadas de uma única sequência.
- COLMAP produz `transforms.json`.
- Splatfacto conclui e exporta um ou mais arquivos `.ply`.
- ZIP contém splat, configuração/checkpoints e manifesto de proveniência.

## Limite atual

Este notebook ainda não declara o vídeo final como pronto. O Gaussian Splat precisa ser inspecionado, alinhado com o CRS/origem local da cena Blender e integrado à câmera geográfica. A maquete OSM/DEM continua sendo geometria de contexto; extrusão de edifícios não é fotogrametria nem fachada fotorrealista.

## Referências oficiais

- Kaggle Notebooks: https://www.kaggle.com/docs/notebooks
- Kaggle uso eficiente de GPU: https://www.kaggle.com/docs/efficient-gpu-usage
- Nerfstudio Splatfacto: https://docs.nerf.studio/nerfology/methods/splat.html
- Nerfstudio CLI: https://docs.nerf.studio/reference/cli/index.html
- KartaView API: https://kartaview.org/doc/photos
- KartaView termos: https://kartaview.org/terms
- CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
