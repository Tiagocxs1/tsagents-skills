#!/usr/bin/env python3
"""Generate a 30-piece Guardian social campaign as editable hybrid SVG + PNG."""

from __future__ import annotations

import base64
import hashlib
import json
import re
import time
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

from guardian_vector_posts import (
    campaign_text,
    prepare_campaign_fonts,
    prepare_photo,
    sha256,
)

W, H = 1080, 1350
NAVY = "#04344C"
INK = "#061C2A"
RED = "#CB3033"
SLATE = "#506A76"
CYAN = "#00FFFF"
WHITE = "#FFFFFF"
PALE = "#EAF0F2"
MUTED = "#C7D7DE"


def txt(lines, x, y, size, step, color, family, weight, fonts, max_width,
        tracking=0, opacity=1):
    if isinstance(lines, str):
        lines = [lines]
    return [
        campaign_text(
            line, x, y + index * step, size, color, family, weight,
            fonts, max_width, tracking, opacity
        )
        for index, line in enumerate(lines)
    ]


def photo_layer(uri, box, clip_id):
    x, y, width, height = (int(box[k]) for k in ("x", "y", "width", "height"))
    return [
        f'<clipPath id="{clip_id}"><rect x="{x}" y="{y}" width="{width}" height="{height}" rx="0"/></clipPath>',
        f'<image id="photo-{clip_id}" x="{x}" y="{y}" width="{width}" height="{height}" href="{uri}" preserveAspectRatio="none" clip-path="url(#{clip_id})"/>'
    ]


def campaign_svg(post, photo_uri, fonts):
    slug = re.sub(r"[^a-z0-9-]", "-", post["slug"].lower())
    layout = post["layout"]
    box = post["photo_box"]
    kicker = post["kicker"]
    headline = post["headline"]
    support = post["support"]
    cta = post["cta"]
    local = post.get("local_label", "FLORIANÓPOLIS • GRANDE FLORIANÓPOLIS")
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="{slug}-title {slug}-desc">',
        f'<title id="{slug}-title">Guardian — {post["name"]}</title>',
        f'<desc id="{slug}-desc">{post["alt_text"]}</desc>',
        '<defs>',
        '<linearGradient id="shade-left" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#061C2A" stop-opacity=".97"/><stop offset=".72" stop-color="#061C2A" stop-opacity=".82"/><stop offset="1" stop-color="#061C2A" stop-opacity=".08"/></linearGradient>',
        '<linearGradient id="shade-bottom" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#061C2A" stop-opacity="0"/><stop offset=".55" stop-color="#061C2A" stop-opacity=".70"/><stop offset="1" stop-color="#061C2A" stop-opacity=".96"/></linearGradient>',
        '<linearGradient id="photo-soft" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#061C2A" stop-opacity=".12"/><stop offset="1" stop-color="#061C2A" stop-opacity=".42"/></linearGradient>',
        '<linearGradient id="light-panel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#EAF0F2"/></linearGradient>',
        f'<clipPath id="clip-{slug}"><rect x="{box["x"]}" y="{box["y"]}" width="{box["width"]}" height="{box["height"]}"/></clipPath>',
        '</defs>'
    ]
    image = (
        f'<image id="photo-{slug}" x="{box["x"]}" y="{box["y"]}" '
        f'width="{box["width"]}" height="{box["height"]}" href="{photo_uri}" '
        f'preserveAspectRatio="none" clip-path="url(#clip-{slug})"/>'
    )
    if layout == "poster_left":
        parts += [
            f'<rect width="{W}" height="{H}" fill="{NAVY}"/>',
            image,
            '<rect width="1080" height="1350" fill="url(#shade-left)"/>',
            '<path d="M0 0H1080V18H0Z" fill="#CB3033"/>',
            '<path d="M76 225H164" stroke="#00FFFF" stroke-width="4"/>'
        ]
        parts += txt(kicker, 76, 195, 20, 26, CYAN, "Manrope", 800, fonts, 850, 2.2)
        parts += txt(headline, 70, 455, post.get("title_size", 116), post.get("title_step", 105), WHITE, "Oswald", 700, fonts, 860, -2.8)
        parts += txt(support, 76, 1095, 27, 39, WHITE, "Manrope", 600, fonts, 890)
        parts += [
            '<path d="M76 1215H292" stroke="#CB3033" stroke-width="7"/>',
            *txt(cta, 76, 1272, 22, 28, WHITE, "Manrope", 800, fonts, 870, 1.2),
            *txt(local, 76, 1320, 16, 20, MUTED, "Manrope", 700, fonts, 870, .6)
        ]

    elif layout == "diagonal":
        parts += [
            f'<rect width="{W}" height="{H}" fill="{NAVY}"/>',
            image,
            '<path d="M0 0H790L515 1350H0Z" fill="#061C2A" fill-opacity=".91"/>',
            '<path d="M805 0L530 1350" stroke="#CB3033" stroke-width="13" fill="none"/>',
            '<path d="M834 0L559 1350" stroke="#FFFFFF" stroke-opacity=".45" stroke-width="2" fill="none"/>',
            '<path d="M74 215H150" stroke="#00FFFF" stroke-width="4"/>'
        ]
        parts += txt(kicker, 74, 188, 19, 24, CYAN, "Manrope", 800, fonts, 690, 2.0)
        parts += txt(headline, 68, 430, post.get("title_size", 108), post.get("title_step", 100), WHITE, "Oswald", 700, fonts, 700, -2.7)
        parts += txt(support, 74, 1095, 25, 38, WHITE, "Manrope", 600, fonts, 690)
        parts += [
            '<path d="M74 1215H272" stroke="#CB3033" stroke-width="7"/>',
            *txt(cta, 74, 1272, 21, 28, WHITE, "Manrope", 800, fonts, 690, .8),
            *txt(local, 74, 1320, 15, 20, MUTED, "Manrope", 700, fonts, 690, .3)
        ]

    elif layout == "split_right":
        parts += [
            f'<rect width="{W}" height="{H}" fill="{NAVY}"/>',
            image,
            '<path d="M0 0H590L510 1350H0Z" fill="#04344C"/>',
            '<path d="M590 0L510 1350" stroke="#CB3033" stroke-width="11" fill="none"/>',
            '<path d="M76 225H142" stroke="#00FFFF" stroke-width="4"/>'
        ]
        parts += txt(kicker, 76, 192, 17, 22, CYAN, "Manrope", 800, fonts, 405, 1.1)
        parts += txt(headline, 70, 440, post.get("title_size", 89), post.get("title_step", 88), WHITE, "Oswald", 700, fonts, 410, -2.0)
        parts += txt(support, 76, 1010, 23, 35, WHITE, "Manrope", 600, fonts, 410)
        parts += [
            '<path d="M76 1190H238" stroke="#CB3033" stroke-width="7"/>',
            *txt(cta, 76, 1244, 19, 26, WHITE, "Manrope", 800, fonts, 410, .6),
            *txt(local, 76, 1310, 14, 18, MUTED, "Manrope", 700, fonts, 410, .1)
        ]

    elif layout == "top_photo":
        parts += [
            f'<rect width="{W}" height="{H}" fill="{NAVY}"/>',
            image,
            '<path d="M0 680C260 730 770 730 1080 668V1350H0Z" fill="#04344C"/>',
            '<path d="M0 680C260 730 770 730 1080 668" stroke="#CB3033" stroke-width="9" fill="none"/>',
            '<path d="M72 835H144" stroke="#00FFFF" stroke-width="4"/>'
        ]
        parts += txt(kicker, 72, 808, 18, 24, CYAN, "Manrope", 800, fonts, 920, 1.8)
        parts += txt(headline, 66, 985, post.get("title_size", 100), post.get("title_step", 92), WHITE, "Oswald", 700, fonts, 940, -2.5)
        parts += txt(support, 74, 1180, 24, 34, WHITE, "Manrope", 600, fonts, 910)
        parts += txt(cta, 74, 1307, 19, 24, WHITE, "Manrope", 800, fonts, 900, .8)

    elif layout == "bottom_photo":
        parts += [
            f'<rect width="{W}" height="{H}" fill="#04344C"/>',
            image,
            '<path d="M0 0H1080V522C730 602 330 612 0 560Z" fill="#04344C"/>',
            '<path d="M0 560C330 612 730 602 1080 522" stroke="#CB3033" stroke-width="9" fill="none"/>',
            '<path d="M76 160H151" stroke="#00FFFF" stroke-width="4"/>'
        ]
        parts += txt(kicker, 76, 135, 18, 24, CYAN, "Manrope", 800, fonts, 925, 1.8)
        parts += txt(headline, 70, 330, post.get("title_size", 108), post.get("title_step", 100), WHITE, "Oswald", 700, fonts, 925, -2.8)
        parts += txt(support, 76, 475, 23, 33, WHITE, "Manrope", 600, fonts, 925)
        parts += [
            '<path d="M76 1245H266" stroke="#CB3033" stroke-width="7"/>',
            *txt(cta, 76, 1305, 20, 25, WHITE, "Manrope", 800, fonts, 925, .7)
        ]

    elif layout == "editorial_light":
        parts += [
            '<rect width="1080" height="1350" fill="url(#light-panel)"/>',
            image,
            '<path d="M0 0H24V1350H0Z" fill="#CB3033"/>',
            '<path d="M72 218H138" stroke="#04344C" stroke-width="4"/>',
            '<path d="M540 160L540 1190" stroke="#506A76" stroke-opacity=".24" stroke-width="2" fill="none"/>'
        ]
        parts += txt(kicker, 72, 190, 17, 24, NAVY, "Manrope", 800, fonts, 425, 1.0)
        parts += txt(headline, 68, 430, post.get("title_size", 86), post.get("title_step", 82), NAVY, "Oswald", 700, fonts, 430, -2.1)
        parts += txt(support, 74, 1000, 22, 32, NAVY, "Manrope", 600, fonts, 425)
        parts += [
            '<path d="M74 1185H250" stroke="#CB3033" stroke-width="7"/>',
            *txt(cta, 74, 1240, 18, 24, NAVY, "Manrope", 800, fonts, 425, .5),
            *txt(local, 74, 1310, 13, 18, SLATE, "Manrope", 700, fonts, 425, .1)
        ]

    elif layout == "product_right":
        parts += [
            f'<rect width="{W}" height="{H}" fill="{NAVY}"/>',
            '<circle cx="780" cy="515" r="350" fill="#FFFFFF" fill-opacity=".07"/>',
            '<rect x="520" y="255" width="500" height="520" rx="24" fill="#FFFFFF"/>',
            image,
            '<path d="M0 0H20V1350H0Z" fill="#CB3033"/>',
            '<path d="M76 220H150" stroke="#00FFFF" stroke-width="4"/>'
        ]
        parts += txt(kicker, 76, 192, 18, 22, CYAN, "Manrope", 800, fonts, 900, 1.7)
        parts += txt(headline, 70, 410, post.get("title_size", 76), post.get("title_step", 76), WHITE, "Oswald", 700, fonts, 390, -1.8)
        parts += txt(support, 74, 960, 24, 34, WHITE, "Manrope", 700, fonts, 900)
        parts += [
            '<path d="M74 1155H258" stroke="#CB3033" stroke-width="7"/>',
            *txt(cta, 74, 1210, 20, 26, WHITE, "Manrope", 800, fonts, 900, .7),
            *txt(local, 74, 1310, 14, 18, MUTED, "Manrope", 700, fonts, 900, .2)
        ]

    elif layout == "vertical_left":
        parts += [
            f'<rect width="{W}" height="{H}" fill="{NAVY}"/>',
            image,
            '<path d="M615 0H1080V1350H540Z" fill="#04344C"/>',
            '<path d="M615 0L540 1350" stroke="#CB3033" stroke-width="12" fill="none"/>',
            '<path d="M685 235H750" stroke="#00FFFF" stroke-width="4"/>'
        ]
        parts += txt(kicker, 685, 205, 16, 22, CYAN, "Manrope", 800, fonts, 330, 1.0)
        parts += txt(headline, 675, 430, post.get("title_size", 78), post.get("title_step", 77), WHITE, "Oswald", 700, fonts, 345, -1.8)
        parts += txt(support, 685, 1000, 21, 31, WHITE, "Manrope", 600, fonts, 330)
        parts += [
            '<path d="M685 1188H835" stroke="#CB3033" stroke-width="7"/>',
            *txt(cta, 685, 1240, 18, 24, WHITE, "Manrope", 800, fonts, 330, .4),
            *txt(local, 685, 1310, 12, 17, MUTED, "Manrope", 700, fonts, 330, .1)
        ]

    elif layout == "band":
        parts += [
            f'<rect width="{W}" height="{H}" fill="{NAVY}"/>',
            image,
            '<rect x="0" y="380" width="1080" height="650" fill="#061C2A" fill-opacity=".46"/>',
            '<rect x="0" y="390" width="1080" height="630" fill="none" stroke="#FFFFFF" stroke-opacity=".22" stroke-width="2"/>',
            '<path d="M72 230H138" stroke="#00FFFF" stroke-width="4"/>',
            '<path d="M0 1030H1080V1350H0Z" fill="#04344C"/>'
        ]
        parts += txt(kicker, 72, 202, 18, 23, CYAN, "Manrope", 800, fonts, 930, 1.8)
        parts += txt(headline, 66, 350, post.get("title_size", 100), post.get("title_step", 95), WHITE, "Oswald", 700, fonts, 940, -2.6)
        parts += txt(support, 74, 1115, 24, 33, WHITE, "Manrope", 600, fonts, 920)
        parts += [
            '<path d="M74 1240H255" stroke="#CB3033" stroke-width="7"/>',
            *txt(cta, 74, 1293, 19, 24, WHITE, "Manrope", 800, fonts, 920, .7)
        ]

    elif layout == "frame":
        parts += [
            '<rect width="1080" height="1350" fill="#04344C"/>',
            '<path d="M0 0H1080V18H0Z" fill="#CB3033"/>',
            image,
            '<path d="M72 242H140" stroke="#00FFFF" stroke-width="4"/>',
            '<path d="M72 960H1008" stroke="#FFFFFF" stroke-opacity=".28" stroke-width="2"/>'
        ]
        parts += txt(kicker, 72, 212, 18, 24, CYAN, "Manrope", 800, fonts, 930, 1.7)
        parts += txt(headline, 66, 360, post.get("title_size", 88), post.get("title_step", 82), WHITE, "Oswald", 700, fonts, 940, -2.5)
        parts += txt(support, 74, 1090, 24, 33, WHITE, "Manrope", 600, fonts, 930)
        parts += [
            '<path d="M74 1215H267" stroke="#CB3033" stroke-width="7"/>',
            *txt(cta, 74, 1272, 20, 26, WHITE, "Manrope", 800, fonts, 930, .8),
            *txt(local, 74, 1320, 14, 18, MUTED, "Manrope", 700, fonts, 930, .1)
        ]

    else:
        raise ValueError(f"Layout não reconhecido: {layout}")

    parts.append("</svg>")
    return "\n".join(parts)


def caption_for(post):
    footers = {
        "condominio": "Cada condomínio tem uma dinâmica própria. A solução adequada depende da avaliação dos acessos, da infraestrutura e da operação prevista. A Guardian atende Florianópolis e Grande Florianópolis. Converse com nossa equipe para discutir as necessidades do seu empreendimento. A imagem é ilustrativa e não representa cliente ou instalação da Guardian.",
        "empresa": "Cada operação tem horários, áreas e fluxos diferentes. A escolha precisa considerar as características do imóvel e a rotina da equipe. A Guardian atende empresas em Florianópolis e Grande Florianópolis. Converse com nossa equipe para avaliar as possibilidades para o seu negócio. A imagem é ilustrativa e não representa cliente ou instalação da Guardian.",
        "residencia": "Cada residência tem características próprias de acesso, circulação e uso. Uma avaliação ajuda a priorizar os pontos relevantes e escolher uma solução coerente com o imóvel. A Guardian atende Florianópolis e Grande Florianópolis. Converse com nossa equipe para avaliar as possibilidades para sua casa. A imagem é ilustrativa e não representa cliente ou instalação da Guardian.",
        "manutencao": "A necessidade de manutenção depende do estado dos componentes, do histórico do sistema e das condições de uso. A Guardian atende Florianópolis e Grande Florianópolis com serviços de manutenção de sistemas de segurança. Converse com nossa equipe para avaliar o que precisa ser verificado. A imagem é ilustrativa e não representa serviço executado pela Guardian.",
        "incendio": "A escolha dos componentes depende da aplicação, do ambiente e do projeto técnico pertinente. A Guardian trabalha com equipamentos Intelbras disponíveis em seu acervo de soluções; a instalação e a especificação devem ser avaliadas para cada imóvel. Converse com nossa equipe para discutir as necessidades da sua estrutura. A imagem do produto não representa uma instalação específica.",
        "local": "O primeiro passo é entender o imóvel, o tipo de operação e o serviço necessário. A Guardian atende Florianópolis e Grande Florianópolis, incluindo São José, Palhoça e Biguaçu, conforme a disponibilidade do serviço. Converse com nossa equipe para avaliar as possibilidades para sua estrutura. A imagem é ilustrativa e não representa uma instalação específica."
    }
    extra = {
        "condominio": "Vale envolver administração, conselho e responsáveis técnicos para alinhar prioridades antes de definir os equipamentos.",
        "empresa": "A avaliação considera horários, circulação de pessoas, áreas relevantes e processos de abertura e fechamento.",
        "residencia": "Uma conversa técnica ajuda a priorizar pontos importantes sem partir de uma lista genérica de equipamentos.",
        "manutencao": "O histórico de falhas e as condições dos componentes ajudam a orientar os itens que precisam ser verificados.",
        "incendio": "A especificação deve considerar a aplicação prevista e as normas técnicas pertinentes ao projeto.",
        "local": "A conversa começa pelo contexto do imóvel e pelo serviço que faz sentido para aquela operação."
    }
    body = post["caption_body"].strip()
    caption = body + " " + extra[post["category"]] + " " + footers[post["category"]]
    words = len(caption.split())
    if words < 100:
        caption += " Solicite uma conversa técnica com a Guardian."
        words = len(caption.split())
    if words < 100 or words > 150:
        raise ValueError(f"Legenda fora de 100–150 palavras em {post['slug']}: {words} palavras.")
    return caption + "\n\n" + " ".join(post["hashtags"][:5])


def render_guardian_campaign_30(request, out_dir: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    fonts = prepare_campaign_fonts(out_dir)
    outputs = []
    captions = []
    alts = []
    previews = []

    if len(request.get("posts", [])) != 30:
        raise ValueError("A campanha deve conter exatamente 30 posts.")

    # Preflight all copy widths before downloading/cropping the full image batch.
    preflight_errors = []
    for post in request["posts"]:
        try:
            campaign_svg(post, "data:image/jpeg;base64,AA==", fonts)
        except ValueError as exc:
            preflight_errors.append(f"{post['slug']}: {exc}")
    if preflight_errors:
        raise ValueError("Preflight tipográfico Guardian encontrou problemas:\\n" + "\\n".join(preflight_errors))
    for post in request["posts"]:
        photo_uri, photo_meta = prepare_photo(post)
        svg = campaign_svg(post, photo_uri, fonts)
        slug = post["slug"]
        svg_path = out_dir / f"{slug}.svg"
        png_path = out_dir / f"{slug}.png"
        svg_path.write_text(svg, encoding="utf-8")
        root = ET.parse(svg_path).getroot()
        images = [el for el in root.iter() if el.tag.endswith("image")]
        if len(images) != 1:
            raise ValueError(f"{slug}: esperado exatamente 1 foto incorporada, encontrado {len(images)}.")
        href = images[0].attrib.get("href", "")
        if not href.startswith("data:image/jpeg;base64,"):
            raise ValueError(f"{slug}: fotografia não incorporada como JPEG.")
        decoded = base64.b64decode(href.split(",", 1)[1], validate=True)
        if not decoded.startswith(b"\xff\xd8\xff"):
            raise ValueError(f"{slug}: assinatura JPEG incorreta.")
        if sha256(decoded) != photo_meta["embedded_sha256"]:
            raise ValueError(f"{slug}: hash da foto incorporada não confere.")
        cairosvg.svg2png(url=str(svg_path), write_to=str(png_path), output_width=W, output_height=H)
        with Image.open(png_path) as verify:
            verify.verify()
        with Image.open(png_path) as image:
            if image.size != (W, H):
                raise ValueError(f"{slug}: dimensões de export incorretas: {image.size}.")
            rgb = image.convert("RGB")
            thumb = rgb.copy()
            thumb.thumbnail((180, 225), Image.Resampling.LANCZOS)
            previews.append((slug, thumb.copy()))
        caption = caption_for(post)
        (out_dir / f"{slug}-caption.md").write_text(caption + "\n", encoding="utf-8")
        (out_dir / f"{slug}-alt.txt").write_text(post["alt_text"] + "\n", encoding="utf-8")
        captions.append(f"## {post['name']}\n\n{caption}\n")
        alts.append(f"## {post['name']}\n\n{post['alt_text']}\n")
        outputs.append({
            "slug": slug,
            "name": post["name"],
            "layout": post["layout"],
            "width": W,
            "height": H,
            "ratio": "4:5",
            "svg_bytes": svg_path.stat().st_size,
            "png_bytes": png_path.stat().st_size,
            "caption_words": len(caption.split()),
            "caption_file": f"{slug}-caption.md",
            "alt_file": f"{slug}-alt.txt",
            "source": photo_meta
        })

    captions_path = out_dir / "captions-all.md"
    captions_path.write_text("\n\n".join(captions), encoding="utf-8")
    alts_path = out_dir / "alt-text-all.md"
    alts_path.write_text("\n\n".join(alts), encoding="utf-8")

    cols, rows = 5, 6
    cell_w, cell_h = 216, 258
    sheet = Image.new("RGB", (cols * cell_w, rows * cell_h), (6, 28, 42))
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.truetype(fonts["Manrope"], 15)
    for i, (slug, thumb) in enumerate(previews):
        col, row = i % cols, i // cols
        x, y = col * cell_w + 18, row * cell_h + 7
        sheet.paste(thumb, (x, y))
        draw.text((x, y + 230), f"{i+1:02d}  {slug[:20]}", font=font, fill=(238, 244, 247))
    sheet.save(out_dir / "contact-sheet-30.jpg", quality=93, optimize=True)

    metadata = {
        "project": request.get("project"),
        "campaign": request.get("campaign"),
        "format": "Instagram Feed",
        "dimensions": [W, H],
        "ratio": "4:5",
        "rendered_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "pipeline": "TS Digitais Vector Studio — fotografia incorporada + SVG editável",
        "brand_lock": request["brand"],
        "logo_policy": "No logo asset placed; logo intentionally omitted from these drafts.",
        "fonts": {
            "display": "Oswald variable 700 — SIL Open Font License 1.1",
            "support": "Manrope variable 600/700/800 — SIL Open Font License 1.1",
            "official_guardian_typeface": False
        },
        "posts": outputs,
        "quality_checks": {
            "exactly_30_posts": len(outputs) == 30,
            "all_1080x1350": all(p["width"] == 1080 and p["height"] == 1350 for p in outputs),
            "all_svg_xml_valid": True,
            "one_embedded_jpeg_per_post": True,
            "all_png_exports_verified": True,
            "caption_word_count_100_150": all(100 <= p["caption_words"] <= 150 for p in outputs),
            "individual_alt_text_included": True,
            "visual_review": "Contact sheet generated; individual exports still require final human approval before publication."
        }
    }
    (out_dir / "metadata.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out_dir / "README.txt").write_text(
        "GUARDIAN — CAMPANHA DE 30 POSTS 4:5\n"
        "Formato de cada export: PNG 1080x1350; master SVG editável incluído.\n"
        "Fotografias do acervo Cloudinary Guardian; quando de banco, são ilustrativas e não representam instalações/clientes.\n"
        "Tipografia: Oswald + Manrope (OFL); escolha criativa provisória, não fonte oficial da marca.\n"
        "Paleta: #04344C, #CB3033, #506A76, #00FFFF e #FFFFFF; nenhum verde.\n"
        "Logotipo intencionalmente omitido nestes arquivos para inserção posterior do original aprovado, se desejado.\n"
        "Revisar imagens, permissões de uso e alt texts contra os exports antes de publicar.\n",
        encoding="utf-8"
    )

    zip_path = out_dir / "guardian-campanha-30-posts-4x5.zip"
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=7) as archive:
        for file in sorted(out_dir.iterdir()):
            if file.is_file() and file.name != zip_path.name:
                archive.write(file, file.name)

    print(json.dumps({
        "status": "success",
        "rendered_posts": len(outputs),
        "dimensions": "1080x1350",
        "captions": len(captions),
        "caption_words_min": min(p["caption_words"] for p in outputs),
        "caption_words_max": max(p["caption_words"] for p in outputs),
        "files": len(list(out_dir.iterdir())),
        "zip": zip_path.name
    }, ensure_ascii=False, indent=2))
