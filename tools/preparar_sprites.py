#!/usr/bin/env python3
# Real Fighters 3DS 0.3.7: sprites embutidos iguais ao Mobile
# (6 lutadores x 5 skins x 10 poses = 300), logo aprovado e
# 3 cenarios, so escala proporcional, personagens sem alteracao.
# Fonte de TODOS, incluindo o Alex: ../mobile/app/src/main/assets/
# sprites/<lutador>/skin<N>/ (mesmos PNGs do sprites.zip), pra as
# duas versoes ficarem exatamente iguais. Skins do Alex na ordem
# do Guigo: 1 Jeans Azul (variacao numero 2), 2 Chapeu de Mafia,
# 3 Jaqueta de Couro (numero 4), 4 Cargo Verde (numero 3),
# 5 Jeans Claro (numero 5) - geradas no Mobile por
# tools/extrair_sprites.py alex (placeholder derivado).
# Uso: sem argumento regenera tudo; "--alex" gera so o Alex
# (rode antes o extrair_sprites.py alex do Mobile).
# Saida: gfx/<lutador>.t3s (atlas por lutador), gfx/fundos.t3s.
import sys
from pathlib import Path
from PIL import Image
POSES=["idle","andar","soco","chute","especial","taunt","agachar","pular","hit","vitoria"]
LUT=[("guigo","darkness"),("rodolpho","batuta"),("nuscas","nuscas"),
     ("piu","piu"),("mushi","mushi")]
ALTURA=140
raiz=Path(__file__).resolve().parent.parent
gfx=raiz/"gfx"; gfx.mkdir(exist_ok=True)
sprites=raiz.parent/"mobile"/"app"/"src"/"main"/"assets"/"sprites"

def gerar_alex():
    nomes=[]
    for skin in range(1,6):
        for pose in POSES:
            im=Image.open(sprites/"alex"/f"skin{skin}"/f"{pose}.png").convert("RGBA")
            im=im.resize((round(im.width*ALTURA/im.height),ALTURA),Image.LANCZOS)
            nome=f"alex_s{skin}_{pose}.png"; im.save(gfx/nome); nomes.append(nome)
    (gfx/"alex.t3s").write_text("--atlas -f rgba8888 -z auto\n"+"\n".join(nomes)+"\n")
    print("alex",len(nomes),"(mesmos PNGs do Mobile, ordem nova das skins)")

if "--alex" in sys.argv:
    gerar_alex(); sys.exit(0)

for origem,destino in LUT:
    nomes=[]
    for skin in range(1,6):
        for pose in POSES:
            im=Image.open(sprites/origem/f"skin{skin}"/f"{pose}.png").convert("RGBA")
            im=im.resize((round(im.width*ALTURA/im.height),ALTURA),Image.LANCZOS)
            nome=f"{destino}_s{skin}_{pose}.png"; im.save(gfx/nome); nomes.append(nome)
    (gfx/f"{destino}.t3s").write_text("--atlas -f rgba8888 -z auto\n"+"\n".join(nomes)+"\n")
    print(destino,len(nomes))
gerar_alex()
# logo + cenarios do Mobile
assets=raiz.parent/"mobile"/"app"/"src"/"main"/"assets"
logo=Image.open(assets/"logo.png").convert("RGBA")
logo.resize((round(logo.width*210/logo.height),210),Image.LANCZOS).save(gfx/"logo.png")
nomes=["logo.png"]
for c in ["bar","terror","treino"]:
    Image.open(assets/"cenarios"/f"{c}.png").convert("RGB").resize((400,225),Image.LANCZOS).save(gfx/f"cenario_{c}.png")
    nomes.append(f"cenario_{c}.png")
(gfx/"fundos.t3s").write_text("--atlas -f rgba8888 -z auto\n"+"\n".join(nomes)+"\n")
print("fundos",nomes)
