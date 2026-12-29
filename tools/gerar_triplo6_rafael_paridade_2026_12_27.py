#!/usr/bin/env python3
"""Triplo6 Rafael rf6_* Mobile 0.321.0 -> 3DS/R36S. Slots derivados rafael_f livres (18/24, 6 sem slot), R36S slot variante livre, sem tocar levas anteriores, ticks/caixas intactos. 60%/40%, local sem subir. Uso: triplo6-3ds|triplo6-r36s"""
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
           / "triplo6-rafael-2026-12-27/backups")

POSES = ('idle_cambaleio_lateral', 'bloquear_palmas', 'bloquear_agachado_palmas', 'agachar_apoiando_joelho', 'impacto_guarda_escorrega', 'impacto_agachado_recua', 'apanhar_tronco_gira', 'apanhar_aereo_caindo', 'soco_baixo_girando', 'soco_aereo_mergulho', 'chute_aereo_girando', 'dash_tras_escorrega', 'virar_passo_lateral', 'virar_agachado_passo', 'pouso_escorregando', 'pouso_agachado_apoio', 'entrar_guarda_cambaleio', 'sair_guarda_cambaleio', 'subir_cambaleio', 'descer_cambaleio', 'dash_frente_mergulho', 'freada_cambaleio', 'especial_prep_giro', 'super_prep_cambaleio')

SLOT_3DS = {'idle_cambaleio_lateral': ('rafael_f24', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'bloquear_palmas': ('rafael_f25', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'bloquear_agachado_palmas': ('rafael_f26', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'agachar_apoiando_joelho': ('rafael_f27', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'impacto_guarda_escorrega': ('rafael_f28', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'impacto_agachado_recua': ('rafael_f29', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'apanhar_tronco_gira': ('rafael_f38', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'apanhar_aereo_caindo': ('rafael_f41', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'soco_baixo_girando': ('rafael_f42', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'soco_aereo_mergulho': ('rafael_f47', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'chute_aereo_girando': ('rafael_f48', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'dash_tras_escorrega': ('rafael_f49', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'virar_passo_lateral': ('rafael_f50', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'virar_agachado_passo': ('rafael_f51', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'pouso_escorregando': ('rafael_f52', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'pouso_agachado_apoio': ('rafael_f53', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'entrar_guarda_cambaleio': ('rafael_f55', 'derivado_livre', 'slot derivado f livre; semantica aproximada'), 'sair_guarda_cambaleio': ('rafael_f56', 'derivado_livre', 'slot derivado f livre; semantica aproximada')}

SLOT_R36S = {'idle_cambaleio_lateral': ('andar3', 'slot variante livre'), 'bloquear_palmas': ('taunt2', 'slot variante livre'), 'bloquear_agachado_palmas': ('esquiva3', 'slot variante livre'), 'agachar_apoiando_joelho': ('tonto3', 'slot variante livre'), 'impacto_guarda_escorrega': ('vitoria2', 'slot variante livre'), 'impacto_agachado_recua': ('tonto2', 'slot variante livre'), 'apanhar_tronco_gira': ('cair25', 'slot variante livre'), 'apanhar_aereo_caindo': ('pular25', 'slot variante livre'), 'soco_baixo_girando': ('chute2', 'slot variante livre'), 'soco_aereo_mergulho': ('chute3', 'slot variante livre'), 'chute_aereo_girando': ('chute25', 'slot variante livre'), 'dash_tras_escorrega': ('dash4', 'slot variante livre'), 'virar_passo_lateral': ('correr25', 'slot variante livre'), 'virar_agachado_passo': ('correr25_b', 'slot variante livre'), 'pouso_escorregando': ('correr2', 'slot variante livre'), 'pouso_agachado_apoio': ('correr3', 'slot variante livre'), 'entrar_guarda_cambaleio': ('correr15', 'slot variante livre'), 'sair_guarda_cambaleio': ('taunt15_c', 'slot variante livre'), 'subir_cambaleio': ('pular2', 'slot variante livre'), 'descer_cambaleio': ('vitoria25', 'slot variante livre'), 'dash_frente_mergulho': ('especial15', 'slot variante livre'), 'freada_cambaleio': ('taunt2_c', 'slot variante livre'), 'especial_prep_giro': ('especial2', 'slot variante livre'), 'super_prep_cambaleio': ('tonto2_c', 'slot variante livre')}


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
                           / f"rf6_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"rf6_{pose}", "slot": rotulo,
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
    dados = {"data": "2026-12-27", "plataforma": plataforma,
             "fonte": "Mobile 0.321.0 rf6_* Rafael (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo6-rafael-paridade-2026-12-27.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-rafael-paridade-2026-12-27.json",
                     "historia-rafael-paridade-2026-12-27.json",
                     "triplo3-rafael-paridade-2026-12-27.json",
                     "triplo4-rafael-paridade-2026-12-27.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("rafael/")}
    alvos = []
    for pose in POSES:
        if pose not in SLOT_3DS: continue
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) in (18,24)
    frac_ref = 0.80
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo6 3ds rafael: 18/24 poses mapeadas (6 sem slot), "
          f"{feitos} slots regravados")
    for pose in POSES:
        if pose not in SLOT_3DS: continue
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
    manifesto = base / "tools/triplo6-rafael-paridade-2026-12-27.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-rafael-paridade-2026-12-27.json",
                     "historia-rafael-paridade-2026-12-27.json",
                     "triplo3-rafael-paridade-2026-12-27.json",
                     "triplo4-rafael-paridade-2026-12-27.json"):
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
    assert len({a[2] for a in alvos}) in (18,24)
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
    print(f"triplo6 r36s rafael: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo6-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo6-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo6_rafael_paridade_2026_12_27.py "
                 "triplo6-3ds|triplo6-r36s")
