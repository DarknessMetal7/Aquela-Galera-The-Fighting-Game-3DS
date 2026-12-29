#!/usr/bin/env python3
"""Triplo3 Sombra so3_* Mobile 0.289.0 -> 3DS/R36S. Slots meio livres 4 + derivado f132-f151 (var/meio esgotados), R36S slot variante livre, sem tocar levas anteriores, ticks/caixas intactos. 60%/40%, local sem subir. Uso: triplo3-3ds|triplo3-r36s"""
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
           / "triplo3-sombra-2026-12-26/backups")

POSES = ('vitoria_manto_aberto', 'esquiva_recuo_baixo', 'cair_rolando_manto', 'levantar_apoio_garra', 'rolamento_meio_manto', 'max_energia_subindo', 'taunt_garra_levantada', 'derrota_ajoelhado_manto', 'entrada_manto_vento', 'andar_passo_cruzado', 'correr_passada_baixa', 'apanhar_aereo_manto', 'rec_aerea_giro_manto', 'apanhar_costas_curvado', 'bloquear_manto_frente', 'bloquear_agachado_baixo', 'pular_subida_garra', 'agachar_manto_chao', 'pouso_agachado_manto', 'impacto_guarda_agachado_recua', 'sair_guarda_passo', 'entrar_guarda_agachado', 'dash_tras_manto', 'virar_olhar_ombro')

SLOT_3DS = {
    "vitoria_manto_aberto": ("meio_sombra_17", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "esquiva_recuo_baixo": ("meio_sombra_18", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "cair_rolando_manto": ("meio_sombra_20", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "levantar_apoio_garra": ("meio_sombra_21", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "rolamento_meio_manto": ("sombra_f132", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "max_energia_subindo": ("sombra_f133", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "taunt_garra_levantada": ("sombra_f134", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "derrota_ajoelhado_manto": ("sombra_f135", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "entrada_manto_vento": ("sombra_f136", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "andar_passo_cruzado": ("sombra_f137", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "correr_passada_baixa": ("sombra_f138", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "apanhar_aereo_manto": ("sombra_f139", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "rec_aerea_giro_manto": ("sombra_f140", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "apanhar_costas_curvado": ("sombra_f141", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "bloquear_manto_frente": ("sombra_f142", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "bloquear_agachado_baixo": ("sombra_f143", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "pular_subida_garra": ("sombra_f144", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "agachar_manto_chao": ("sombra_f145", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "pouso_agachado_manto": ("sombra_f146", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "impacto_guarda_agachado_recua": ("sombra_f147", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "sair_guarda_passo": ("sombra_f148", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "entrar_guarda_agachado": ("sombra_f149", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "dash_tras_manto": ("sombra_f150", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
    "virar_olhar_ombro": ("sombra_f151", "meio_derivado_livre", "slot meio/derivado livre; semantica aproximada"),
}
SLOT_R36S = {
    "vitoria_manto_aberto": ("vitoria25_b", "slot variante livre"),
    "esquiva_recuo_baixo": ("esquiva_c", "slot variante livre"),
    "cair_rolando_manto": ("cair_c", "slot variante livre"),
    "levantar_apoio_garra": ("levantar25_b", "slot variante livre"),
    "rolamento_meio_manto": ("esquiva2_b", "slot variante livre"),
    "max_energia_subindo": ("especial15_b", "slot variante livre"),
    "taunt_garra_levantada": ("taunt2_b", "slot variante livre"),
    "derrota_ajoelhado_manto": ("cair25_b", "slot variante livre"),
    "entrada_manto_vento": ("idle_b", "slot variante livre"),
    "andar_passo_cruzado": ("andar2_b", "slot variante livre"),
    "correr_passada_baixa": ("correr2_b", "slot variante livre"),
    "apanhar_aereo_manto": ("hit2_c", "slot variante livre"),
    "rec_aerea_giro_manto": ("esquiva3_b", "slot variante livre"),
    "apanhar_costas_curvado": ("idle2_b", "slot variante livre"),
    "bloquear_manto_frente": ("bloquear2_b", "slot variante livre"),
    "bloquear_agachado_baixo": ("agachar15_b", "slot variante livre"),
    "pular_subida_garra": ("dash3_c", "slot variante livre"),
    "agachar_manto_chao": ("agachar2_c", "slot variante livre"),
    "pouso_agachado_manto": ("agachar_d", "slot variante livre"),
    "impacto_guarda_agachado_recua": ("bloquear2_c", "slot variante livre"),
    "sair_guarda_passo": ("idle2_c", "slot variante livre"),
    "entrar_guarda_agachado": ("bloquear15_c", "slot variante livre"),
    "dash_tras_manto": ("dash4_b", "slot variante livre"),
    "virar_olhar_ombro": ("virar2_b", "slot variante livre"),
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
                           / f"so3_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"so3_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.289.0 so3_* Sombra (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo3-sombra-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-sombra-paridade-2026-12-26.json",
                     "historia-sombra-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("sombra/")}
    alvos = []
    for pose in POSES:
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) == 24
    idle = Image.open(gfx / "meio_sombra_10.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo3 3ds sombra: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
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
    manifesto = base / "tools/triplo3-sombra-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-sombra-paridade-2026-12-26.json",
                     "historia-sombra-paridade-2026-12-26.json"):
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
    print(f"triplo3 r36s sombra: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo3-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo3-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo3_sombra_paridade_2026_12_26.py "
                 "triplo3-3ds|triplo3-r36s")
