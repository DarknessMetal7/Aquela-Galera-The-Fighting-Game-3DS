#!/usr/bin/env python3
"""Triplo4 Rafael rf4_* Mobile 0.299.0 -> 3DS/R36S. Slots var livres 23 + derivado f36, R36S slot variante livre, sem tocar levas anteriores, ticks/caixas intactos. 60%/40%, local sem subir. Uso: triplo4-3ds|triplo4-r36s"""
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
MOBILE_RAFAEL = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets"
                / "sprites/rafael/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo4-rafael-2026-12-26/backups")

POSES = ('entrada_cambaleando', 'taunt_riso_bebado', 'vitoria_comemora_cambaleando', 'tonto_olhos_girando', 'derrota_joelhos', 'andar_cambaleando', 'andar_tras_cambaleando', 'correr_cambaleando', 'pular_giro_bebado', 'rolamento_mao_chao', 'esquiva_abaixa_bebado', 'cair_de_costas', 'levantar_cambaleando', 'rec_aerea_giro', 'max_carregando_bebado', 'chute_cambaleando', 'rasteira_giro_bebado', 'empurrao_palmas_bebado', 'especial_giro_bebado', 'forte_soco_giro', 'unico_chute_alto_bebado', 'frente_avanco_cambaleando', 'recuo_escorregando', 'super_giro_final')

SLOT_3DS = {
    "entrada_cambaleando": ("rafael_var18", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "taunt_riso_bebado": ("rafael_var19", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "vitoria_comemora_cambaleando": ("rafael_var20", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "tonto_olhos_girando": ("rafael_var21", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "derrota_joelhos": ("rafael_var22", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "andar_cambaleando": ("rafael_var24", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "andar_tras_cambaleando": ("rafael_var25", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "correr_cambaleando": ("rafael_var26", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "pular_giro_bebado": ("rafael_var27", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "rolamento_mao_chao": ("rafael_var28", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "esquiva_abaixa_bebado": ("rafael_var32", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "cair_de_costas": ("rafael_var33", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "levantar_cambaleando": ("rafael_var34", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "rec_aerea_giro": ("rafael_var37", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "max_carregando_bebado": ("rafael_var38", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "chute_cambaleando": ("rafael_var39", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "rasteira_giro_bebado": ("rafael_var41", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "empurrao_palmas_bebado": ("rafael_var42", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "especial_giro_bebado": ("rafael_var47", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "forte_soco_giro": ("rafael_var48", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "unico_chute_alto_bebado": ("rafael_var49", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "frente_avanco_cambaleando": ("rafael_var51", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "recuo_escorregando": ("rafael_var53", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
    "super_giro_final": ("rafael_f36", "var_derivado_livre", "slot var/derivado livre; semantica aproximada"),
}

SLOT_R36S = {
    "entrada_cambaleando": ("idle3_b", "slot variante livre"),
    "taunt_riso_bebado": ("taunt15_b", "slot variante livre"),
    "vitoria_comemora_cambaleando": ("vitoria25_b", "slot variante livre"),
    "tonto_olhos_girando": ("tonto_c", "slot variante livre"),
    "derrota_joelhos": ("cair15_b", "slot variante livre"),
    "andar_cambaleando": ("andar3_b", "slot variante livre"),
    "andar_tras_cambaleando": ("dash4_c", "slot variante livre"),
    "correr_cambaleando": ("correr_c", "slot variante livre"),
    "pular_giro_bebado": ("cair2_b", "slot variante livre"),
    "rolamento_mao_chao": ("esquiva_c", "slot variante livre"),
    "esquiva_abaixa_bebado": ("esquiva2_b", "slot variante livre"),
    "cair_de_costas": ("cair15_c", "slot variante livre"),
    "levantar_cambaleando": ("levantar25_b", "slot variante livre"),
    "rec_aerea_giro": ("cair2_c", "slot variante livre"),
    "max_carregando_bebado": ("especial2_b", "slot variante livre"),
    "chute_cambaleando": ("chute2_c", "slot variante livre"),
    "rasteira_giro_bebado": ("esquiva3_c", "slot variante livre"),
    "empurrao_palmas_bebado": ("bloquear_e", "slot variante livre"),
    "especial_giro_bebado": ("especial15_b", "slot variante livre"),
    "forte_soco_giro": ("hit2_b", "slot variante livre"),
    "unico_chute_alto_bebado": ("correr_e", "slot variante livre"),
    "frente_avanco_cambaleando": ("correr3_b", "slot variante livre"),
    "recuo_escorregando": ("idle25_c", "slot variante livre"),
    "super_giro_final": ("especial25_b", "slot variante livre"),
}


def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
    """alvos: [(pose, Path destino, rotulo, ressalva)]."""
    feitos = 0
    pasta_backup.mkdir(parents=True, exist_ok=True)
    for pose, destino, rotulo, ressalva in alvos:
        chave = f"rafael/{rotulo}"
        atual = hashlib.md5(destino.read_bytes()).hexdigest()
        antes_reg = anteriores.get(chave)
        if antes_reg and antes_reg.get("depois") == atual:
            registros[chave] = antes_reg
            continue
        copia = pasta_backup / destino.name
        if not copia.exists():
            copia.write_bytes(destino.read_bytes())
        fonte = Image.open(MOBILE_RAFAEL
                           / f"rf4_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"rf4_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.299.0 rf4_* Rafael (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo4-rafael-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-rafael-paridade-2026-12-26.json",
                     "historia-rafael-paridade-2026-12-26.json",
                     "triplo3-rafael-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("rafael/")}
    alvos = []
    for pose in POSES:
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) == 24
    idle = Image.open(gfx / "meio_rafael_10.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo4 3ds rafael: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"rafael/{SLOT_3DS[pose][0]}"]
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
    manifesto = base / "tools/triplo4-rafael-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-rafael-paridade-2026-12-26.json",
                     "historia-rafael-paridade-2026-12-26.json",
                     "triplo3-rafael-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("rafael/")}
    destino_dir = base / "gamedata/sprites/rafael-nazario/skin1"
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
        reg = registros[f"rafael/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((8, pose_idx), 1000))
        reg["permille_base"] = base_perm
        reg["ch"] = 8
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo4 r36s rafael: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"rafael/{SLOT_R36S[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"],
              reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"],
              "permille", reg["permille_base"], "->",
              reg["permille"])
    if feitos:
        partes = sorted((base / "tools").glob(
            "sprites-rafael-nazario-parte*.zip"))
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
                    z.write(p, f"gamedata/sprites/rafael-nazario/skin1/"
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
    if sys.argv[1:] == ["triplo4-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo4-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo4_rafael_paridade_2026_12_26.py "
                 "triplo4-3ds|triplo4-r36s")
