#!/usr/bin/env python3
"""Triplo5 Rafael rf5_* Mobile 0.310.0 -> 3DS/R36S. Slot derivado rafael_f00-f23 livre, R36S slot variante livre, sem tocar levas anteriores, ticks/caixas intactos. 60%/40%, local sem subir. Uso: triplo5-3ds|triplo5-r36s"""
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
           / "triplo5-rafael-2026-12-26/backups")

POSES = ('bloquear_cambaleando', 'bloquear_agachado', 'agachar_descendo', 'impacto_guarda_recua', 'impacto_guarda_agachado', 'apanhar_cambaleando', 'apanhar_aereo', 'soco_baixo_cambaleando', 'soco_aereo_descendo', 'chute_aereo_descendo', 'dash_tras_cambaleando', 'dash_frente_cambaleando', 'virar_giro', 'virar_agachado_giro', 'pouso_mao_chao', 'pouso_agachado', 'entrar_guarda_passo', 'sair_guarda_passo', 'subir_guarda_passo', 'descer_guarda_passo', 'pre_pulo_agachado', 'idle_quicando_bebado', 'freada_escorregando', 'apanhar_giro_costas')

SLOT_3DS = {
    "bloquear_cambaleando": ("rafael_f00", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "bloquear_agachado": ("rafael_f01", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "agachar_descendo": ("rafael_f02", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "impacto_guarda_recua": ("rafael_f03", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "impacto_guarda_agachado": ("rafael_f04", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "apanhar_cambaleando": ("rafael_f05", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "apanhar_aereo": ("rafael_f06", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "soco_baixo_cambaleando": ("rafael_f07", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "soco_aereo_descendo": ("rafael_f08", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "chute_aereo_descendo": ("rafael_f09", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "dash_tras_cambaleando": ("rafael_f10", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "dash_frente_cambaleando": ("rafael_f11", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "virar_giro": ("rafael_f12", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "virar_agachado_giro": ("rafael_f13", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "pouso_mao_chao": ("rafael_f14", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "pouso_agachado": ("rafael_f15", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "entrar_guarda_passo": ("rafael_f16", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "sair_guarda_passo": ("rafael_f17", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "subir_guarda_passo": ("rafael_f18", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "descer_guarda_passo": ("rafael_f19", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "pre_pulo_agachado": ("rafael_f20", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "idle_quicando_bebado": ("rafael_f21", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "freada_escorregando": ("rafael_f22", "derivado_livre", "slot derivado livre; semantica aproximada"),
    "apanhar_giro_costas": ("rafael_f23", "derivado_livre", "slot derivado livre; semantica aproximada"),
}

SLOT_R36S = {
    "bloquear_cambaleando": ("bloquear2", "slot variante/intermediario livre"),
    "bloquear_agachado": ("agachar_e", "slot variante/intermediario livre"),
    "agachar_descendo": ("agachar2", "slot variante/intermediario livre"),
    "impacto_guarda_recua": ("hit15", "slot variante/intermediario livre"),
    "impacto_guarda_agachado": ("agachar15", "slot variante/intermediario livre"),
    "apanhar_cambaleando": ("hit2", "slot variante/intermediario livre"),
    "apanhar_aereo": ("cair25_c", "slot variante/intermediario livre"),
    "soco_baixo_cambaleando": ("soco2", "slot variante/intermediario livre"),
    "soco_aereo_descendo": ("soco15", "slot variante/intermediario livre"),
    "chute_aereo_descendo": ("chute15", "slot variante/intermediario livre"),
    "dash_tras_cambaleando": ("dash2", "slot variante/intermediario livre"),
    "dash_frente_cambaleando": ("dash3", "slot variante/intermediario livre"),
    "virar_giro": ("idle2_c", "slot variante/intermediario livre"),
    "virar_agachado_giro": ("agachar25", "slot variante/intermediario livre"),
    "pouso_mao_chao": ("cair15", "slot variante/intermediario livre"),
    "pouso_agachado": ("esquiva2", "slot variante/intermediario livre"),
    "entrar_guarda_passo": ("idle3", "slot variante/intermediario livre"),
    "sair_guarda_passo": ("taunt2_b", "slot variante/intermediario livre"),
    "subir_guarda_passo": ("andar2", "slot variante/intermediario livre"),
    "descer_guarda_passo": ("cair2", "slot variante/intermediario livre"),
    "pre_pulo_agachado": ("pular15", "slot variante/intermediario livre"),
    "idle_quicando_bebado": ("idle2", "slot variante/intermediario livre"),
    "freada_escorregando": ("correr2_b", "slot variante/intermediario livre"),
    "apanhar_giro_costas": ("tonto2_b", "slot variante/intermediario livre"),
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
                           / f"rf5_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"rf5_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.310.0 rf5_* Rafael (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo5-rafael-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-rafael-paridade-2026-12-26.json",
                     "historia-rafael-paridade-2026-12-26.json",
                     "triplo3-rafael-paridade-2026-12-26.json",
                     "triplo4-rafael-paridade-2026-12-26.json"):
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
    print(f"triplo5 3ds rafael: 24 poses mapeadas, "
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
    manifesto = base / "tools/triplo5-rafael-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-rafael-paridade-2026-12-26.json",
                     "historia-rafael-paridade-2026-12-26.json",
                     "triplo3-rafael-paridade-2026-12-26.json",
                     "triplo4-rafael-paridade-2026-12-26.json"):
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
    print(f"triplo5 r36s rafael: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo5-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo5-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo5_rafael_paridade_2026_12_26.py "
                 "triplo5-3ds|triplo5-r36s")
