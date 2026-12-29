#!/usr/bin/env python3
"""Triplo4 Alex a4_* Mobile 0.295.0 -> 3DS/R36S. Slots var/meio livres 9+2 + derivado f60-f67/f33/f35/f36/f38/f41, R36S slot variante livre, sem tocar levas anteriores, ticks/caixas intactos. 60%/40%, local sem subir. Uso: triplo4-3ds|triplo4-r36s"""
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
MOBILE_ALEX = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets"
                / "sprites/alex/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo4-alex-2026-12-26/backups")

POSES = ('bloquear_bracos_cruzados', 'bloquear_agachado_baixo', 'agachar_descendo', 'impacto_guarda_recua', 'impacto_guarda_agachado_recua', 'apanhar_recuo_cabeca', 'soco_preciso_prep', 'soco_baixo_esticado', 'soco_aereo_descendo', 'chute_aereo_descendo', 'corte_costas_prep', 'avanco_rapido_passo', 'dash_tras_passo', 'dash_frente_ombro', 'virar_olhar_ombro', 'virar_agachado_giro', 'pouso_joelho_dobrado', 'pouso_agachado_mao_chao', 'entrar_guarda_passo', 'sair_guarda_passo', 'subir_guarda_passo', 'descer_guarda_passo', 'pre_pulo_agachado', 'idle_quicando')

SLOT_3DS = {
    "bloquear_bracos_cruzados": ("alex_var32", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "bloquear_agachado_baixo": ("alex_var33", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "agachar_descendo": ("alex_var34", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "impacto_guarda_recua": ("alex_var37", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "impacto_guarda_agachado_recua": ("alex_var42", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "apanhar_recuo_cabeca": ("alex_var47", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "soco_preciso_prep": ("alex_var48", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "soco_baixo_esticado": ("alex_var49", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "soco_aereo_descendo": ("alex_var51", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "chute_aereo_descendo": ("meio_alex_27", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "corte_costas_prep": ("meio_alex_28", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "avanco_rapido_passo": ("alex_f60", "derivado_livre", "slot derivado f livre; semantica aproximada"),
    "dash_tras_passo": ("alex_f61", "derivado_livre", "slot derivado f livre; semantica aproximada"),
    "dash_frente_ombro": ("alex_f62", "derivado_livre", "slot derivado f livre; semantica aproximada"),
    "virar_olhar_ombro": ("alex_f63", "derivado_livre", "slot derivado f livre; semantica aproximada"),
    "virar_agachado_giro": ("alex_f64", "derivado_livre", "slot derivado f livre; semantica aproximada"),
    "pouso_joelho_dobrado": ("alex_f65", "derivado_livre", "slot derivado f livre; semantica aproximada"),
    "pouso_agachado_mao_chao": ("alex_f66", "derivado_livre", "slot derivado f livre; semantica aproximada"),
    "entrar_guarda_passo": ("alex_f67", "derivado_livre", "slot derivado f livre; semantica aproximada"),
    "sair_guarda_passo": ("alex_f33", "derivado_livre", "slot derivado f livre; semantica aproximada"),
    "subir_guarda_passo": ("alex_f35", "derivado_livre", "slot derivado f livre; semantica aproximada"),
    "descer_guarda_passo": ("alex_f36", "derivado_livre", "slot derivado f livre; semantica aproximada"),
    "pre_pulo_agachado": ("alex_f38", "derivado_livre", "slot derivado f livre; semantica aproximada"),
    "idle_quicando": ("alex_f41", "derivado_livre", "slot derivado f livre; semantica aproximada"),
}
SLOT_R36S = {
    "bloquear_bracos_cruzados": ("bloquear_c", "slot variante livre"),
    "bloquear_agachado_baixo": ("bloquear_d", "slot variante livre"),
    "agachar_descendo": ("agachar_c", "slot variante livre"),
    "impacto_guarda_recua": ("bloquear_e", "slot variante livre"),
    "impacto_guarda_agachado_recua": ("bloquear15_c", "slot variante livre"),
    "apanhar_recuo_cabeca": ("hit2_c", "slot variante livre"),
    "soco_preciso_prep": ("idle3_b", "slot variante livre"),
    "soco_baixo_esticado": ("agachar2_c", "slot variante livre"),
    "soco_aereo_descendo": ("cair2_c", "slot variante livre"),
    "chute_aereo_descendo": ("chute15_c", "slot variante livre"),
    "corte_costas_prep": ("virar_b", "slot variante livre"),
    "avanco_rapido_passo": ("correr_c", "slot variante livre"),
    "dash_tras_passo": ("correr_d", "slot variante livre"),
    "dash_frente_ombro": ("correr_e", "slot variante livre"),
    "virar_olhar_ombro": ("virar2_b", "slot variante livre"),
    "virar_agachado_giro": ("tonto2_c", "slot variante livre"),
    "pouso_joelho_dobrado": ("cair15_b", "slot variante livre"),
    "pouso_agachado_mao_chao": ("cair25_b", "slot variante livre"),
    "entrar_guarda_passo": ("idle2_c", "slot variante livre"),
    "sair_guarda_passo": ("idle25_b", "slot variante livre"),
    "subir_guarda_passo": ("idle25_c", "slot variante livre"),
    "descer_guarda_passo": ("agachar_d", "slot variante livre"),
    "pre_pulo_agachado": ("cair2_b", "slot variante livre"),
    "idle_quicando": ("idle3_c", "slot variante livre"),
}


def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
    """alvos: [(pose, Path destino, rotulo, ressalva)]."""
    feitos = 0
    pasta_backup.mkdir(parents=True, exist_ok=True)
    for pose, destino, rotulo, ressalva in alvos:
        chave = f"alex/{rotulo}"
        atual = hashlib.md5(destino.read_bytes()).hexdigest()
        antes_reg = anteriores.get(chave)
        if antes_reg and antes_reg.get("depois") == atual:
            registros[chave] = antes_reg
            continue
        copia = pasta_backup / destino.name
        if not copia.exists():
            copia.write_bytes(destino.read_bytes())
        fonte = Image.open(MOBILE_ALEX
                           / f"a4_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"a4_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.295.0 a4_* Alex (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo4-alex-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-alex-paridade-2026-12-26.json",
                     "triplo3-alex-paridade-2026-12-26.json",
                     "historia-alex-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("alex/")}
    alvos = []
    for pose in POSES:
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) == 24
    idle = Image.open(gfx / "meio_alex_10.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo4 3ds alex: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"alex/{SLOT_3DS[pose][0]}"]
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
    manifesto = base / "tools/triplo4-alex-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-alex-paridade-2026-12-26.json",
                     "triplo3-alex-paridade-2026-12-26.json",
                     "historia-alex-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("alex/")}
    destino_dir = base / "gamedata/sprites/alex/skin1"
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
        reg = registros[f"alex/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((5, pose_idx), 1000))
        reg["permille_base"] = base_perm
        reg["ch"] = 5
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo4 r36s alex: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"alex/{SLOT_R36S[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"],
              reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"],
              "permille", reg["permille_base"], "->",
              reg["permille"])
    if feitos:
        partes = sorted((base / "tools").glob(
            "sprites-alex-parte*.zip"))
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
                    z.write(p, f"gamedata/sprites/alex/skin1/"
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
        sys.exit("uso: gerar_triplo4_alex_paridade_2026_12_26.py "
                 "triplo4-3ds|triplo4-r36s")
