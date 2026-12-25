#!/usr/bin/env python3
"""Renders-espelho 0.76.0 BIBLIOTECA DE REPLAYS (296-298).
Retratos reais de gfx/ (aprovados) + paineis por codigo --
NAO e captura do 3DS, guardados (regra 3 imagens/3h)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
NOMES = ["darkness", "batuta", "nuscas", "piu", "mushi", "alex"]


def font(n, bold=True):
    return ImageFont.truetype(F if bold else FR, n)


def fundo():
    im = Image.new("RGB", (960, 540), (16, 10, 34))
    d = ImageDraw.Draw(im)
    for i in range(18):
        f = i / 17
        d.rectangle([0, i * 30, 960, i * 30 + 31],
                    fill=(16 + int(30 * f), 10,
                          34 + int(40 * (1 - f))))
    d.polygon([(0, 540), (960, 540), (960, 452), (0, 452)],
              fill=(38, 26, 58))
    d.line([(0, 452), (960, 452)], fill=(147, 82, 255),
           width=3)
    return im, d


def retrato(im, quem, x, y, tam=40):
    sp = Image.open(BASE / "gfx" / f"{NOMES[quem]}_f29.png")
    sp = sp.convert("RGBA").resize((tam, tam), Image.NEAREST)
    im.paste(sp, (x, y), sp)


def titulo(d, txt, sub):
    d.text((480, 46), txt, font=font(38),
           fill=(250, 204, 21), anchor="mm")
    d.text((480, 88), sub, font=font(19, False),
           fill=(216, 180, 254), anchor="mm")
    d.rectangle([180, 110, 780, 114], fill=(147, 82, 255))


def placa(d, y, sel):
    cor = (109, 40, 217) if sel else (24, 16, 48)
    borda = (250, 204, 21) if sel else (120, 84, 190)
    d.rounded_rectangle([90, y, 870, y + 52], 10,
                        fill=cor, outline=borda, width=3)


def linha(im, d, y, sel, a, b, nome, sub, fixo=False):
    placa(d, y, sel)
    retrato(im, a, 112, y + 6)
    retrato(im, b, 808, y + 6)
    d.text((166, y + 17), nome, font=font(23),
           fill=(255, 255, 255), anchor="lm")
    d.text((166, y + 40), sub, font=font(15, False),
           fill=(255, 238, 238) if sel else (190, 175, 220),
           anchor="lm")
    if fixo:
        d.rounded_rectangle([714, y + 7, 792, y + 27], 6,
                            fill=(250, 204, 21))
        d.text((753, y + 17), "FIXO", font=font(14),
               fill=(30, 16, 8), anchor="mm")


def rodape(d, l1, l2):
    d.text((480, 492), l1, font=font(16, False),
           fill=(200, 180, 230), anchor="mm")
    d.text((480, 516), l2, font=font(16, False),
           fill=(200, 180, 230), anchor="mm")


# 296: a lista (6 por pagina, mais nova primeiro)
im, d = fundo()
titulo(d, "REPLAYS", "7 de 12 guardados · mais nova primeiro")
dados = [
    (0, 5, "DARKNESS x ALEX",
     "Arcade 1v1 · Praça da Turma · 1:23 · 18/12/2026 22:41 · 1,7 MB", True),
    (1, 3, "BATUTA x PIU",
     "VS CPU 2v2 · Usina do Metal · 2:05 · 18/12/2026 21:07 · 2,5 MB", False),
    (4, 0, "MUSHI x DARKNESS",
     "Arcade 1v1 · Corredor do Terror · 0:58 · 17/12/2026 23:52 · 1,2 MB", False),
    (2, 5, "NUSCAS x ALEX",
     "VS Jogador 1v1 · Prática · 1:41 · 17/12/2026 20:15 · 2,0 MB", True),
    (3, 4, "PIU x MUSHI",
     "VS CPU 3v3 · Usina do Metal · 3:12 · 16/12/2026 19:03 · 3,4 MB", False),
    (5, 1, "ALEX x BATUTA",
     "Arcade 1v1 · Praça da Turma · 1:02 · sem data · 1,2 MB", False),
]
for i, (a, b, nome, sub, fixo) in enumerate(dados):
    linha(im, d, 118 + i * 58, i == 0, a, b, nome, sub, fixo)
rodape(d, "Cima/baixo escolhe · L/R página 1/2 · A assistir",
       "X fixa/desfixa (fixo nunca sai sozinho) · Y apaga · B volta")
im.save(OUT / "296-biblioteca-replays-lista.png")

# 297: confirmacao de apagar na linha + aviso
im, d = fundo()
titulo(d, "REPLAYS", "Replay corrompido foi removido da lista")
for i, (a, b, nome, sub, fixo) in enumerate(dados[:4]):
    y = 118 + i * 58
    linha(im, d, y, i == 1, a, b, nome, sub, fixo)
    if i == 1:
        d.rounded_rectangle([90, y, 870, y + 52], 10,
                            fill=(120, 10, 20),
                            outline=(248, 113, 113), width=3)
        d.text((480, y + 26),
               "APAGAR ESTE REPLAY? A confirma · B cancela",
               font=font(22), fill=(255, 255, 255), anchor="mm")
d.rounded_rectangle([150, 372, 810, 452], 14,
                    fill=(24, 16, 48), outline=(250, 204, 21),
                    width=3)
d.text((480, 398), "B cancela a confirmação antes de sair",
       font=font(19), fill=(250, 204, 21), anchor="mm")
d.text((480, 428), "assistir e sair volta pra lista, não pro menu",
       font=font(17, False), fill=(235, 230, 250), anchor="mm")
rodape(d, "Y apaga com confirmação na própria linha",
       "corrompido sai da lista com aviso, sem travar")
im.save(OUT / "297-biblioteca-replays-apagar-aviso.png")

# 298: poda, fixada, migracao e teto
im, d = fundo()
titulo(d, "BIBLIOTECA NO SD", "12 espaços · teto ~42,6 MB (limite 64 MB)")
caixas = [
    (60, "LUTA NOVA", ["Arcade/VS/PvP host", "espaço livre primeiro",
                       "escrita atômica", "tmp → bak → destino"],
     (74, 222, 128)),
    (350, "ENCHEU (12)", ["sai a mais antiga", "que NÃO estiver fixa",
                          "12 fixas: luta nova", "vira entrada extra"],
     (250, 204, 21)),
    (640, "ARQUIVO ANTIGO", ["última luta das", "versões anteriores",
                              "migra sozinho pro", "espaço livre (rename)"],
     (196, 132, 255)),
]
for x, cab, linhas, cor in caixas:
    d.rounded_rectangle([x, 140, x + 260, 330], 14,
                        fill=(24, 16, 48), outline=cor, width=3)
    d.text((x + 130, 170), cab, font=font(21), fill=cor,
           anchor="mm")
    for i, ln in enumerate(linhas):
        d.text((x + 130, 212 + i * 32), ln,
               font=font(17, False), fill=(235, 230, 250),
               anchor="mm")
for x in (320, 610):
    d.polygon([(x, 225), (x + 26, 235), (x, 245)],
              fill=(250, 204, 21))
d.rounded_rectangle([150, 362, 810, 452], 14,
                    fill=(24, 16, 48), outline=(248, 113, 113),
                    width=3)
d.text((480, 390), "replay antigo de quadro 202 continua legível",
       font=font(19), fill=(255, 255, 255), anchor="mm")
d.text((480, 422),
       "save RFPT3 · PvP v3 · frame data intactos",
       font=font(17, False), fill=(235, 230, 250), anchor="mm")
rodape(d, "MENU > REPLAYS mostra quantas lutas estão guardadas",
       "espelho por código, não é captura do 3DS")
im.save(OUT / "298-biblioteca-replays-poda-migracao.png")
print("renders 296-298 OK")
