#!/usr/bin/env python3
"""Triplo3 Piu p3_* Mobile 0.287.0 -> 3DS/R36S. Slots var/meio livres 12+12 (restam 8 var + 3 meio), R36S slot variante livre, sem tocar levas anteriores, ticks/caixas intactos. 60%/40%, local sem subir. Uso: triplo3-3ds|triplo3-r36s"""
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
MOBILE_PIU = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets"
                / "sprites/piu/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo3-piu-2026-12-26/backups")

POSES = ('andartras_passo_cruzado', 'esquiva_saida_rolando', 'cair_rolando_ombro', 'tonto_maos_cabeca', 'vitoria_dedos_rima', 'rodado_curto_saida', 'levantar_joelho_apoio', 'derrota_deitado_lado', 'rolamento_entrada', 'recuo_passos_rapidos', 'rodado_forte_saida', 'esforco_soltando', 'max_saida_notas', 'beat_final_prep', 'rec_aerea_pouso', 'correr_passada_longa', 'taunt_maos_cintura', 'entrada_giro_aponta', 'rasteira_retorno', 'chute_aereo_descendo', 'apanhar_tronco', 'bloquear_impacto', 'empurrao_retorno', 'chute_rodado_saida')

SLOT_3DS = {
    "andartras_passo_cruzado": ("piu_var00", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "esquiva_saida_rolando": ("piu_var02", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "cair_rolando_ombro": ("piu_var03", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "tonto_maos_cabeca": ("piu_var05", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "vitoria_dedos_rima": ("piu_var06", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "rodado_curto_saida": ("piu_var10", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "levantar_joelho_apoio": ("piu_var11", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "derrota_deitado_lado": ("piu_var16", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "rolamento_entrada": ("piu_var17", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "recuo_passos_rapidos": ("piu_var20", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "rodado_forte_saida": ("piu_var21", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "esforco_soltando": ("piu_var25", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "max_saida_notas": ("meio_piu_00", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "beat_final_prep": ("meio_piu_01", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "rec_aerea_pouso": ("meio_piu_04", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "correr_passada_longa": ("meio_piu_05", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "taunt_maos_cintura": ("meio_piu_06", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "entrada_giro_aponta": ("meio_piu_13", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "rasteira_retorno": ("meio_piu_15", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "chute_aereo_descendo": ("meio_piu_16", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "apanhar_tronco": ("meio_piu_17", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "bloquear_impacto": ("meio_piu_21", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "empurrao_retorno": ("meio_piu_22", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "chute_rodado_saida": ("meio_piu_23", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
}
SLOT_R36S = {
    "andartras_passo_cruzado": ("andar3_b", "slot variante livre"),
    "esquiva_saida_rolando": ("esquiva_b", "slot variante livre"),
    "cair_rolando_ombro": ("cair_b", "slot variante livre"),
    "tonto_maos_cabeca": ("tonto_b", "slot variante livre"),
    "vitoria_dedos_rima": ("vitoria_b", "slot variante livre"),
    "rodado_curto_saida": ("chute2_b", "slot variante livre"),
    "levantar_joelho_apoio": ("levantar25_b", "slot variante livre"),
    "derrota_deitado_lado": ("agachar_b", "slot variante livre"),
    "rolamento_entrada": ("esquiva_c", "slot variante livre"),
    "recuo_passos_rapidos": ("dash_b", "slot variante livre"),
    "rodado_forte_saida": ("correr_c", "slot variante livre"),
    "esforco_soltando": ("idle3_c", "slot variante livre"),
    "max_saida_notas": ("especial15_c", "slot variante livre"),
    "beat_final_prep": ("soco2_b", "slot variante livre"),
    "rec_aerea_pouso": ("pular2_b", "slot variante livre"),
    "correr_passada_longa": ("correr_b", "slot variante livre"),
    "taunt_maos_cintura": ("taunt_b", "slot variante livre"),
    "entrada_giro_aponta": ("idle2_b", "slot variante livre"),
    "rasteira_retorno": ("agachar_c", "slot variante livre"),
    "chute_aereo_descendo": ("chute15_c", "slot variante livre"),
    "apanhar_tronco": ("hit_b", "slot variante livre"),
    "bloquear_impacto": ("bloquear_b", "slot variante livre"),
    "empurrao_retorno": ("dash4_b", "slot variante livre"),
    "chute_rodado_saida": ("correr_d", "slot variante livre"),
}


def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
    """alvos: [(pose, Path destino, rotulo, ressalva)]."""
    feitos = 0
    pasta_backup.mkdir(parents=True, exist_ok=True)
    for pose, destino, rotulo, ressalva in alvos:
        chave = f"piu/{rotulo}"
        atual = hashlib.md5(destino.read_bytes()).hexdigest()
        antes_reg = anteriores.get(chave)
        if antes_reg and antes_reg.get("depois") == atual:
            registros[chave] = antes_reg
            continue
        copia = pasta_backup / destino.name
        if not copia.exists():
            copia.write_bytes(destino.read_bytes())
        fonte = Image.open(MOBILE_PIU
                           / f"p3_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"p3_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.287.0 p3_* Piu (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo3-piu-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-piu-paridade-2026-12-26.json",
                     "historia-piu-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("piu/")}
    alvos = []
    for pose in POSES:
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) == 24
    idle = Image.open(gfx / "meio_piu_10.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo3 3ds piu: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"piu/{SLOT_3DS[pose][0]}"]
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
    manifesto = base / "tools/triplo3-piu-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-piu-paridade-2026-12-26.json",
                     "historia-piu-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("piu/")}
    destino_dir = base / "gamedata/sprites/piu/skin1"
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
        reg = registros[f"piu/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((3, pose_idx), 1000))
        reg["permille_base"] = base_perm
        reg["ch"] = 3
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo3 r36s piu: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"piu/{SLOT_R36S[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"],
              reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"],
              "permille", reg["permille_base"], "->",
              reg["permille"])
    if feitos:
        partes = sorted((base / "tools").glob(
            "sprites-piu-parte*.zip"))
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
                    z.write(p, f"gamedata/sprites/piu/skin1/"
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
        sys.exit("uso: gerar_triplo3_piu_paridade_2026_12_26.py "
                 "triplo3-3ds|triplo3-r36s")
