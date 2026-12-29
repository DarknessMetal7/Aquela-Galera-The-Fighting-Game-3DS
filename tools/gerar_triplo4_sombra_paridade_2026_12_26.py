#!/usr/bin/env python3
"""Triplo4 Sombra so4_* Mobile 0.298.0 -> 3DS/R36S. Slots derivado f152-f158/f169-f178 (17 livres; 7 sem slot, atlas esgotado), R36S slot variante livre, sem tocar levas anteriores, ticks/caixas intactos. 60%/40%, local sem subir. Uso: triplo4-3ds|triplo4-r36s"""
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
MOBILE_SOMBRA = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets"
                / "sprites/sombra/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo4-sombra-2026-12-26/backups")

POSES = ('bloquear_garras_cruzadas', 'bloquear_agachado_manto', 'agachar_descendo_manto', 'impacto_guarda_recua', 'impacto_guarda_agachado_baixo', 'apanhar_aereo_arqueado', 'tonto_manto_bambaleando', 'andar_tras_passo_manto', 'dash_frente_manto', 'dash_tras_passo_manto', 'virar_giro_manto', 'virar_agachado_giro', 'pouso_garra_chao', 'pouso_agachado_garra_chao', 'entrar_guarda_passo', 'sair_guarda_agachado_passo', 'subir_guarda_passo', 'descer_guarda_passo', 'pre_pulo_agachado_manto', 'idle_manto_ondulando', 'apanhar_giro_costas', 'esquiva_giro_baixo', 'correr_manto_voando', 'pular_descendo_garra')

SLOT_3DS = {
    "bloquear_garras_cruzadas": ("sombra_f152", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "bloquear_agachado_manto": ("sombra_f153", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "agachar_descendo_manto": ("sombra_f154", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "impacto_guarda_recua": ("sombra_f155", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "impacto_guarda_agachado_baixo": ("sombra_f156", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "apanhar_aereo_arqueado": ("sombra_f157", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "tonto_manto_bambaleando": ("sombra_f158", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "andar_tras_passo_manto": ("sombra_f169", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "dash_frente_manto": ("sombra_f170", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "dash_tras_passo_manto": ("sombra_f171", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "virar_giro_manto": ("sombra_f172", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "virar_agachado_giro": ("sombra_f173", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "pouso_garra_chao": ("sombra_f174", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "pouso_agachado_garra_chao": ("sombra_f175", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "entrar_guarda_passo": ("sombra_f176", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "sair_guarda_agachado_passo": ("sombra_f177", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "subir_guarda_passo": ("sombra_f178", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "descer_guarda_passo": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "pre_pulo_agachado_manto": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "idle_manto_ondulando": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "apanhar_giro_costas": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "esquiva_giro_baixo": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "correr_manto_voando": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "pular_descendo_garra": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
}
SLOT_R36S = {
    "bloquear_garras_cruzadas": ("bloquear_d", "slot variante livre"),
    "bloquear_agachado_manto": ("bloquear_e", "slot variante livre"),
    "agachar_descendo_manto": ("agachar_e", "slot variante livre"),
    "impacto_guarda_recua": ("especial15_c", "slot variante livre"),
    "impacto_guarda_agachado_baixo": ("taunt15_b", "slot variante livre"),
    "apanhar_aereo_arqueado": ("cair15_b", "slot variante livre"),
    "tonto_manto_bambaleando": ("tonto_c", "slot variante livre"),
    "andar_tras_passo_manto": ("andar3_b", "slot variante livre"),
    "dash_frente_manto": ("dash2_c", "slot variante livre"),
    "dash_tras_passo_manto": ("dash4_c", "slot variante livre"),
    "virar_giro_manto": ("chute3_b", "slot variante livre"),
    "virar_agachado_giro": ("chute2_b", "slot variante livre"),
    "pouso_garra_chao": ("cair2_b", "slot variante livre"),
    "pouso_agachado_garra_chao": ("cair2_c", "slot variante livre"),
    "entrar_guarda_passo": ("idle3_b", "slot variante livre"),
    "sair_guarda_agachado_passo": ("idle3_c", "slot variante livre"),
    "subir_guarda_passo": ("especial2_b", "slot variante livre"),
    "descer_guarda_passo": ("especial2_c", "slot variante livre"),
    "pre_pulo_agachado_manto": ("cair15_c", "slot variante livre"),
    "idle_manto_ondulando": ("idle25_b", "slot variante livre"),
    "apanhar_giro_costas": ("chute15_c", "slot variante livre"),
    "esquiva_giro_baixo": ("especial25_b", "slot variante livre"),
    "correr_manto_voando": ("correr_c", "slot variante livre"),
    "pular_descendo_garra": ("chute2_c", "slot variante livre"),
}


def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
    """alvos: [(pose, Path destino, rotulo, ressalva)]."""
    feitos = 0
    pasta_backup.mkdir(parents=True, exist_ok=True)
    for pose, destino, rotulo, ressalva in alvos:
        chave = f"sombra/{rotulo}"
        atual = hashlib.md5(destino.read_bytes()).hexdigest()
        antes_reg = anteriores.get(chave)
        if antes_reg and antes_reg.get("depois") == atual:
            registros[chave] = antes_reg
            continue
        copia = pasta_backup / destino.name
        if not copia.exists():
            copia.write_bytes(destino.read_bytes())
        fonte = Image.open(MOBILE_SOMBRA
                           / f"so4_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"so4_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.298.0 so4_* Sombra (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo4-sombra-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-sombra-paridade-2026-12-26.json",
                     "historia-sombra-paridade-2026-12-26.json",
                     "triplo3-sombra-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("sombra/")}
    alvos = []
    for pose in POSES:
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        if rotulo is None:
            print(" SEM SLOT 3DS", pose); continue
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) == 17
    idle = Image.open(gfx / "meio_sombra_10.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo4 3ds sombra: 17/24 poses mapeadas (7 sem slot), "
          f"{feitos} slots regravados")
    for pose in POSES:
        if SLOT_3DS[pose][0] is None: continue
        reg = registros[f"sombra/{SLOT_3DS[pose][0]}"]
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
    manifesto = base / "tools/triplo4-sombra-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-sombra-paridade-2026-12-26.json",
                     "historia-sombra-paridade-2026-12-26.json",
                     "triplo3-sombra-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("sombra/")}
    destino_dir = base / "gamedata/sprites/sombra/skin1"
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
        reg = registros[f"sombra/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((11, pose_idx), 1000))
        reg["permille_base"] = base_perm
        reg["ch"] = 11
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo4 r36s sombra: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"sombra/{SLOT_R36S[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"],
              reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"],
              "permille", reg["permille_base"], "->",
              reg["permille"])
    if feitos:
        partes = sorted((base / "tools").glob(
            "sprites-sombra-parte*.zip"))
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
                    z.write(p, f"gamedata/sprites/sombra/skin1/"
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
        sys.exit("uso: gerar_triplo4_sombra_paridade_2026_12_26.py "
                 "triplo4-3ds|triplo4-r36s")
