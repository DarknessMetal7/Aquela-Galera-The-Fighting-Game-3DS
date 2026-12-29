#!/usr/bin/env python3
"""HUD retrato 3DS -- atualizado 2026-12-26 (teste obsoleto).

Historico: a versao anterior (0.24.4/0.24.5, Opcao A) exigia
que cada retrato 64x64 fosse recorte nativo pixel a pixel do
sprite *_f29.png, retrato 80x80 com moldura amarela/vermelha,
gfx.zip com 1343 arquivos e VERSAO_JOGO 0.162.0. Isso deixou
de ser a realidade aprovada: na leva triplo os sprites de luta
foram redesenhados (o f29 atual e o corpo inteiro menor, o
retrato aprovado vem da folha do personagem -- conferido
visualmente em 2026-12-26: rosto/ombros certos dos 12, incl.
Darkness magrinho de cabelao roxo e Sombra de capuz/olhos
vermelhos), o HUD do video usa retrato 72x72 com moldura roxa
dos dois lados (2026-12-22/26) e o zip cresceu com as levas.

O que este teste trava agora (sem afrouxar):
- os 12 retratos 64x64 exatos, por md5 pinado (qualquer troca
  de arte quebra o teste e pede conferencia visual nova);
- cobertura alfa > 50% (rosto/ombros, nao quadrado vazio);
- atlas retratos.t3s na ordem do main.c, incl. sombra;
- HUD atual: 72x72 roxo (168,85,247) dos dois lados, nome ao
  lado, chips abaixo, pausa fora do retrato, contain sem
  esticar, foto fixa (sem frame/animacao no desenho);
- gfx.zip integro com os retratos dentro e sem perder
  arquivos (>= 1961, contagem de 2026-12-26);
- banner/icone/logo intactos (md5) e RSF SystemMode 64MB.
Versao: so o formato e conferido; o pino exato e do
coordenador no bump (nao perseguir versao aqui)."""
import hashlib
import re
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
# md5 pinados em 2026-12-26 apos conferencia visual dos 12
RETRATOS = {
    "darkness": "31273805567e4fe0faf767d37c52dd81",
    "batuta": "c9e77f96ecc532cd47e0cbf75e7f936c",
    "nuscas": "9d60c4c71b9c43a11d01ed8c0f0486d8",
    "piu": "56463c726377cccb55a25a76141d3bdf",
    "mushi": "23466a97695e28832ca4eab8f26eacbb",
    "alex": "ff043c742bae67d14239c91e21b6e314",
    "joao": "ac6b3b8bbf82e5a91713b1be32049ce7",
    "jonathan": "c24dffdd659ac45034924a57ed8d8e98",
    "rafael": "6d348df10bf1f9ca232ef82b74351966",
    "gil": "42a15293ca841c3d625e51a74206add4",
    "pv": "51a14e5b81c4d2fb3ad4bc2ca03c941f",
    "sombra": "6a1a76952bef6fc6e5000fcc4760835b",
}

for nome, md5 in RETRATOS.items():
    caminho = GFX / f"retrato_{nome}.png"
    atual = hashlib.md5(caminho.read_bytes()).hexdigest()
    assert atual == md5, (nome, atual)
    retrato = Image.open(caminho).convert("RGBA")
    assert retrato.size == (64, 64), (nome, retrato.size)
    alfa = retrato.getchannel("A")
    cobertura = sum(1 for v in alfa.getdata() if v > 40) / 4096
    assert cobertura > 0.50, (nome, cobertura)
    print(nome, "retrato 64x64 md5 pinado, cobertura",
          f"{cobertura:.0%}")

t3s = (GFX / "retratos.t3s").read_text().splitlines()
assert t3s[0] == "--atlas -f rgba8888 -z auto", t3s[0]
assert t3s[1:] == [f"retrato_{n}.png" for n in RETRATOS], t3s
print("retratos.t3s: 12 retratos na ordem, sombra por ultimo")

main = (BASE / "source/main.c").read_text()
assert re.search(r'#define VERSAO_JOGO "\d+\.\d+\.\d+"', main)
for trecho in (
    '#include "retratos_t3x.h"',
    # HUD do video: 72x72, moldura roxa dos dois lados
    "retratoM(lut[0].quem,lut[0].skin,24,44,72,72,0,"
    "COR(168,85,247))",
    "retratoM(lut[1].quem,lut[1].skin,864,44,72,72,1,",
    "COR(168,85,247));",
    "112,74,", "848,74,",              # nome ao lado do retrato
    "rectM(x,y,w,h,COR(26,12,48))",    # fundo roxo escuro
    "float esc=(largR<altR?largR:altR)/64.0f",  # contain
    "caixaM(x,150,largChip,42",        # chips abaixo do retrato
    "caixaM(458,492,44,32",            # pausa fora do retrato
):
    assert trecho in main, trecho
# foto fixa: o desenho do retrato nao depende de frame/animacao
corpo = main[main.index("static void retratoMTint("):
             main.index("static void retratoSombraM(")]
assert "frame" not in corpo and "FR_" not in corpo, corpo
print("main.c: HUD 72x72 roxo, nome ao lado, fixo, sem esticar")

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    assert len(nomes) >= 1961, len(nomes)
    assert z.testzip() is None
    for nome in RETRATOS:
        assert f"gfx/retrato_{nome}.png" in nomes, nome
    assert "gfx/retratos.t3s" in nomes
print("gfx.zip: integro, 12 retratos + t3s dentro, sem perda")

esperado = {"banner.png": "9823b193f8cbd37324831b60d812e323",
            "icon.png": "62cd1b405b78cf18dafde13c3da4ec28",
            "gfx/logo.png": "07560a5499baf76e9e58f99bc2af3317"}
for rel, md5 in esperado.items():
    atual = hashlib.md5((BASE / rel).read_bytes()).hexdigest()
    assert atual == md5, (rel, atual)
assert "SystemMode: 64MB" in (BASE / "RealFighters3DS.rsf").read_text()
print("test_hud_retrato: OK (12 retratos pinados, HUD roxo "
      "72x72, zip integro, banner/icone/logo/RSF intactos)")
