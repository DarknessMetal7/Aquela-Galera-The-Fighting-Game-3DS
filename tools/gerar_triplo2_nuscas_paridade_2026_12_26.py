"""Triplo 2 do Nuscas (n2_*, Mobile 0.263.0) -> 3DS/R36S.

Molde: gerar_triplo4_batuta_paridade_2026_12_26.py: as 24 poses
n2_* do Nuscas entram na IMAGEM de um slot LIVRE da mesma familia
semantica (sem tocar slot das 264 t_* -- trava contra o manifesto
triplo), sem token/clip/tick/caixa/dano/save novo. Diferente do
Batuta/Darkness (sem livre, derivado f_*), o Nuscas so tinha a
leva t_*: livres reais conferidos 35 var + 23 meio; usados
15 var + 9 meio, livres restantes 20 var + 14 meio -- nenhum
slot derivado f_* precisou. R36S nuscas segue 187 PNG (variantes
_b/_c livres de sobra, ch=2). Card do Nuscas de frente (molde
dos outros, rosto de frente fiel a folha D, veredito do Guigo
pendente) aplicado: 3DS gfx/card_nuscas.png 240x320, R36S
card_frente.png 450x600. Escala pela fracao de conteudo do
canvas, pes na base do slot; pose larga alarga o canvas ate 2,2x
sem deformar (R36S: permille LARG_POSE_LARGA ch=2 multiplicado
pelo mesmo fator, emitido no manifesto + tabela mesclada pra
colar no main.c). So o Nuscas; Jhonatan fora. Ressalvas das
folhas: esquiva guarda agachada; taunt mao apontando; empurrao
palmas fundidas; chute aereo joelho dobrado; correr aereo; soco
giratorio extensao total; bloquear rosto escondido. Folha gerada
da referencia aprovada: nao e desenho a mao nem igual ao video
(60%/40%), local sem subir. Manifesto:
tools/triplo2-nuscas-paridade-2026-12-26.json em cada repo;
reaplicar sem regenerar nao mexe (hash confere).
Uso: gerar_triplo2_nuscas_paridade_2026_12_26.py triplo2-3ds|triplo2-r36s
"""
import hashlib
import importlib.util
import json
import re
import sys
import zipfile
from pathlib import Path

from PIL import Image

AQUI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "paridade", AQUI / "gerar_paridade_video_2026_12_25.py")
par = importlib.util.module_from_spec(spec)
spec.loader.exec_module(par)

RAIZ = Path.home() / "workspace"
MOBILE_NUSCAS = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets"
                / "sprites/nuscas/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo2-nuscas-2026-12-26/backups")
CARD = (RAIZ / "jogo-luta-3ds/opcoes/nuscas-triplo2-2026-12-26"
        / "card-nuscas-frente-ilustracao.png")

POSES = ("esquiva_desvio_lateral tonto_cabeca_girando "
         "cair_girando_costas rolamento_saida_guarda "
         "andartras_guarda_alta taunt_chamando_mao "
         "super_giro_total_meio vitoria_folha_alta "
         "levantar_giro_guarda derrota_joelhos_caindo "
         "entrada_passo_folhas rasteira_giro_baixo "
         "empurrao_palmas_folhas chute_aereo_mergulho "
         "giro_avancando_meio rec_aerea_virando "
         "soco_aereo_descendente correr_impulso_baixo "
         "soco_baixo_prep chute_rodado_prep_joelho "
         "andar_contato_frente apanhar_aereo_arqueado "
         "soco_giratorio_meio bloquear_agachado_fechado").split()

# pose n2_* -> (arquivo slot 3DS, semantica do slot, ressalva)
# nuscas livres: 35 var + 23 meio (t_* 24 ocupados); usados
# 15 var + 9 meio, restantes 20 var + 14 meio, sem derivado f_*
SLOT_3DS = {
    "esquiva_desvio_lateral": ("meio_nuscas_10", "idle_b",
        "sem esquiva livre; desvio em idle variante; le guarda "
        "agachada"),
    "tonto_cabeca_girando": ("nuscas_var26", "tonto_b", ""),
    "cair_girando_costas": ("nuscas_var07", "cair_c", ""),
    "rolamento_saida_guarda": ("meio_nuscas_25", "levantar_c",
        "saida do rolamento em levantar variante"),
    "andartras_guarda_alta": ("meio_nuscas_09", "andar3_b",
        "passo pra tras em andar variante; direcao so no jogo"),
    "taunt_chamando_mao": ("nuscas_var38", "taunt_b",
        "mao chamando le apontando"),
    "super_giro_total_meio": ("nuscas_var19", "especial_c",
        "sem super livre; giro total em especial variante"),
    "vitoria_folha_alta": ("meio_nuscas_18", "vitoria_c", ""),
    "levantar_giro_guarda": ("nuscas_var09", "levantar_b", ""),
    "derrota_joelhos_caindo": ("meio_nuscas_14", "cair_c",
        "joelhos caindo em cair variante"),
    "entrada_passo_folhas": ("meio_nuscas_20", "andar2_c",
        "sem entrada livre; passo de entrada em andar variante"),
    "rasteira_giro_baixo": ("nuscas_var12", "agachar_b",
        "varrida baixa em agachar variante; perna estendida alta"),
    "empurrao_palmas_folhas": ("nuscas_var40", "dedicada_b",
        "empurrao em dedicada variante; palmas fundidas"),
    "chute_aereo_mergulho": ("nuscas_var53", "chute2_c",
        "mergulho com joelho dobrado"),
    "giro_avancando_meio": ("nuscas_var39", "dedicada_prep_b",
        "giro avancando em dedicada prep variante; costas "
        "parciais"),
    "rec_aerea_virando": ("nuscas_var08", "pular_b", ""),
    "soco_aereo_descendente": ("nuscas_var22", "pular_c",
        "sem soco livre; soco descendente em pular variante"),
    "correr_impulso_baixo": ("meio_nuscas_26", "correr15",
        "aereo, dois pes fora do chao"),
    "soco_baixo_prep": ("meio_nuscas_12", "agachar_b",
        "prep do soco baixo em agachar variante"),
    "chute_rodado_prep_joelho": ("nuscas_var29", "chute_b", ""),
    "andar_contato_frente": ("nuscas_var27", "andar_b", ""),
    "apanhar_aereo_arqueado": ("nuscas_var28", "hit2_b", ""),
    "soco_giratorio_meio": ("nuscas_var24", "idle3_b",
        "sem soco/giro livre; giratorio em idle variante; "
        "extensao total"),
    "bloquear_agachado_fechado": ("meio_nuscas_24", "bloquear_c",
        "rosto escondido atras dos antebracos"),
}
SLOT_R36S = {
    "esquiva_desvio_lateral": ("esquiva3_b",
        "le guarda agachada"),
    "tonto_cabeca_girando": ("tonto3_b", ""),
    "cair_girando_costas": ("cair15_c", ""),
    "rolamento_saida_guarda": ("esquiva3_c",
        "saida do rolamento em esquiva variante"),
    "andartras_guarda_alta": ("andar_b",
        "passo pra tras em andar variante; direcao so no jogo"),
    "taunt_chamando_mao": ("taunt15_b",
        "mao chamando le apontando"),
    "super_giro_total_meio": ("especial_c",
        "sem super livre; giro total em especial variante"),
    "vitoria_folha_alta": ("vitoria25_b", ""),
    "levantar_giro_guarda": ("levantar_b", ""),
    "derrota_joelhos_caindo": ("cair25_c",
        "joelhos caindo em cair variante"),
    "entrada_passo_folhas": ("taunt15_c",
        "sem entrada livre; passo de entrada em taunt variante"),
    "rasteira_giro_baixo": ("agachar15_b",
        "varrida baixa em agachar variante; perna estendida alta"),
    "empurrao_palmas_folhas": ("dash4_c",
        "empurrao avancando em dash variante; palmas fundidas"),
    "chute_aereo_mergulho": ("chute2_c",
        "mergulho com joelho dobrado"),
    "giro_avancando_meio": ("especial15_c",
        "giro avancando em especial variante; costas parciais"),
    "rec_aerea_virando": ("pular_b", ""),
    "soco_aereo_descendente": ("soco_c", ""),
    "correr_impulso_baixo": ("correr25_b",
        "aereo, dois pes fora do chao"),
    "soco_baixo_prep": ("agachar25_b",
        "prep do soco baixo em agachar variante"),
    "chute_rodado_prep_joelho": ("chute_b", ""),
    "andar_contato_frente": ("andar2_b", ""),
    "apanhar_aereo_arqueado": ("hit2_c", ""),
    "soco_giratorio_meio": ("soco25_c",
        "extensao total"),
    "bloquear_agachado_fechado": ("bloquear2_c",
        "rosto escondido atras dos antebracos"),
}


def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
    """alvos: [(pose, Path destino, rotulo, ressalva)]."""
    feitos = 0
    pasta_backup.mkdir(parents=True, exist_ok=True)
    for pose, destino, rotulo, ressalva in alvos:
        chave = f"nuscas/{rotulo}"
        atual = hashlib.md5(destino.read_bytes()).hexdigest()
        antes_reg = anteriores.get(chave)
        if antes_reg and antes_reg.get("depois") == atual:
            registros[chave] = antes_reg
            continue
        copia = pasta_backup / destino.name
        if not copia.exists():
            copia.write_bytes(destino.read_bytes())
        fonte = Image.open(MOBILE_NUSCAS
                           / f"n2_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"n2_{pose}", "slot": rotulo,
               "arquivo": destino.name, "ressalva": ressalva,
               "canvas_antes": list(antigo.size),
               "canvas_depois": list(tela.size),
               "fator_largura": round(fator, 4),
               "antes": (antes_reg or {}).get("antes", atual),
               "depois": hashlib.md5(
                   destino.read_bytes()).hexdigest()}
        if antes_reg and "permille_base" in antes_reg:
            reg["permille_base"] = antes_reg["permille_base"]
        registros[chave] = reg
        feitos += 1
    return feitos


def _anteriores(caminho):
    if caminho.exists():
        return json.loads(caminho.read_text()).get("slots", {})
    return {}


def _gravar(caminho, plataforma, registros):
    dados = {"data": "2026-12-26", "plataforma": plataforma,
             "fonte": "Mobile 0.263.0 n2_* Nuscas (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo2-nuscas-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot n2 pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("nuscas/")}
    alvos = []
    for pose in POSES:
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) == 24
    idle = Image.open(gfx / "meio_nuscas_10.png").convert("RGBA")  # idle_b
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    # card de frente do Nuscas 240x320 (atlas card_nuscas existente)
    card = Image.open(CARD).convert("RGB").resize(
        (240, 320), Image.LANCZOS)
    destino_card = gfx / "card_nuscas.png"
    import io
    buf = io.BytesIO(); card.save(buf, "PNG")
    if not destino_card.exists() or \
            destino_card.read_bytes() != buf.getvalue():
        copia = BACKUPS / "3ds-slots" / "card_nuscas-antes.png"
        if destino_card.exists() and not copia.exists():
            copia.write_bytes(destino_card.read_bytes())
        destino_card.write_bytes(buf.getvalue())
        feitos += 1
        print("card_nuscas.png de frente aplicado 240x320")
    print(f"triplo2 3ds nuscas: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"nuscas/{SLOT_3DS[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"],
              reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"])
    if feitos:
        entradas = sorted(p for p in gfx.iterdir() if p.is_file())
        with zipfile.ZipFile(base / "gfx.zip", "w",
                             zipfile.ZIP_DEFLATED) as z:
            for p in entradas:
                z.write(p, f"gfx/{p.name}")
        dados = (base / "gfx.zip").read_bytes()
        metade = len(dados) // 2
        (base / "tools/gfx.zip.parte1").write_bytes(dados[:metade])
        (base / "tools/gfx.zip.parte2").write_bytes(dados[metade:])
        print(f"gfx.zip: {len(entradas)} entradas, {len(dados)} "
              f"bytes, sha256 {hashlib.sha256(dados).hexdigest()}")
    return registros


def aplicar_r36s():
    base = RAIZ / "r36s-ports/aquela-galera"
    manifesto = base / "tools/triplo2-nuscas-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("nuscas/")}
    destino_dir = base / "gamedata/sprites/nuscas/skin1"
    alvos = []
    for pose in POSES:
        rotulo, ressalva = SLOT_R36S[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, destino_dir / f"{rotulo}.png",
                      rotulo, ressalva))
    assert len({a[2] for a in alvos}) == 24
    idle = Image.open(destino_dir / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    main_c = (base / "src/main.c").read_text()
    bloco = re.search(r"LARG_POSE_LARGA\[\]\[3\] = \{(.*?)\};",
                      main_c, re.S).group(1)
    larg = {(int(a), int(b)): int(c) for a, b, c in
            re.findall(r"\{(\d+),(\d+),(\d+)\}", bloco)}
    nomes_pose = re.findall(
        r'"([a-z0-9_]+)"',
        re.search(r"POSE_NAME\[NPOSE\] = \{(.*?)\};",
                  main_c, re.S).group(1))
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "r36s-slots")
    for _pose, _dst, rotulo, _r in alvos:
        reg = registros[f"nuscas/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((2, pose_idx), 1000))  # ch=2 nuscas
        reg["permille_base"] = base_perm
        reg["ch"] = 2
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    # card de frente do Nuscas 450x600
    card = Image.open(CARD).convert("RGB").resize(
        (450, 600), Image.LANCZOS)
    destino_card = destino_dir / "card_frente.png"
    import io
    buf = io.BytesIO(); card.save(buf, "PNG")
    if not destino_card.exists() or \
            destino_card.read_bytes() != buf.getvalue():
        copia = BACKUPS / "r36s-slots" / "card_frente-antes.png"
        if destino_card.exists() and not copia.exists():
            copia.write_bytes(destino_card.read_bytes())
        destino_card.write_bytes(buf.getvalue())
        feitos += 1
        print("card_frente.png nuscas de frente aplicado 450x600")
    print(f"triplo2 r36s nuscas: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"nuscas/{SLOT_R36S[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"],
              reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"],
              "permille", reg["permille_base"], "->",
              reg["permille"])
    if feitos:
        partes = sorted((base / "tools").glob(
            "sprites-nuscas-parte*.zip"))
        arquivos = sorted(destino_dir.glob("*.png"))
        n = len(partes)
        grupos, atual, tam = [], [], 0
        limite = sum(p.stat().st_size for p in arquivos) / n * 1.15
        for p in arquivos:
            atual.append(p)
            tam += p.stat().st_size
            if tam >= limite and len(grupos) < n - 1:
                grupos.append(atual)
                atual, tam = [], 0
        grupos.append(atual)
        for parte, grupo in zip(partes, grupos):
            with zipfile.ZipFile(parte, "w",
                                 zipfile.ZIP_DEFLATED) as z:
                for p in grupo:
                    z.write(p, f"gamedata/sprites/nuscas/skin1/"
                               f"{p.name}")
            print(f"  {parte.name}: {len(grupo)} png, "
                  f"{parte.stat().st_size} bytes")
    mesclada = dict(larg)
    for reg in registros.values():
        if reg["permille"] > 1000:
            mesclada[(reg["ch"], reg["pose_idx"])] = reg["permille"]
        elif (reg["ch"], reg["pose_idx"]) in mesclada and \
                reg["permille"] == 1000 and \
                reg["permille_base"] == 1000:
            pass
    entradas = sorted((a, b, c) for (a, b), c in mesclada.items())
    print(f"LARG_POSE_LARGA mesclada: {len(entradas)} entradas "
          f"(antes {len(larg)})")
    saida = BACKUPS.parent / "larg-pose-larga-mesclada.txt"
    linhas = []
    for i in range(0, len(entradas), 6):
        linhas.append("  " + " ".join(
            "{%d,%d,%d}," % e for e in entradas[i:i + 6]))
    saida.write_text("\n".join(linhas) + "\n")
    print("tabela mesclada em", saida)
    return registros


if __name__ == "__main__":
    if sys.argv[1:] == ["triplo2-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo2-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo2_nuscas_paridade_2026_12_26.py "
                 "triplo2-3ds|triplo2-r36s")
