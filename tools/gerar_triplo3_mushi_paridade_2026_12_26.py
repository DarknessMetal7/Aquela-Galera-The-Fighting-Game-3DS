#!/usr/bin/env python3
"""Triplo3 Mushi mu3_* Mobile 0.288.0 -> 3DS/R36S. Slots var/meio livres 12+12 (restam 9 var + 3 meio), R36S slot variante livre, sem tocar levas anteriores, ticks/caixas intactos. 60%/40%, local sem subir. Uso: triplo3-3ds|triplo3-r36s"""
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
MOBILE_MUSHI = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets"
                / "sprites/mushi/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo3-mushi-2026-12-26/backups")

POSES = ('tonto_passos_lentos', 'andartras_passo_cruzado', 'cair_rolando_costas', 'vitoria_bracos_abertos', 'entrada_ajusta_gola', 'taunt_chama_mao', 'max_soltando_energia', 'esquiva_giro_lateral', 'levantar_mao_chao', 'correr_passada_longa', 'rec_aerea_giro', 'empurrao_retorno_palmas', 'chute_judo_retorno', 'andar_passo_longo', 'rolamento_entrada', 'rasteira_retorno', 'chute_aereo_descendo', 'derrota_sentado', 'queda_pesada_levantando', 'bloquear_agachado_impacto', 'palma_baixa_retorno', 'contra_ataque_prep', 'agachar_guarda_baixa', 'bloquear_retorno')

SLOT_3DS = {
    "tonto_passos_lentos": ("mushi_var00", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "andartras_passo_cruzado": ("mushi_var02", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "cair_rolando_costas": ("mushi_var03", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "vitoria_bracos_abertos": ("mushi_var05", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "entrada_ajusta_gola": ("mushi_var06", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "taunt_chama_mao": ("mushi_var10", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "max_soltando_energia": ("mushi_var16", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "esquiva_giro_lateral": ("mushi_var17", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "levantar_mao_chao": ("mushi_var20", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "correr_passada_longa": ("mushi_var21", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "rec_aerea_giro": ("mushi_var25", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "empurrao_retorno_palmas": ("mushi_var32", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "chute_judo_retorno": ("meio_mushi_00", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "andar_passo_longo": ("meio_mushi_01", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "rolamento_entrada": ("meio_mushi_04", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "rasteira_retorno": ("meio_mushi_05", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "chute_aereo_descendo": ("meio_mushi_06", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "derrota_sentado": ("meio_mushi_15", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "queda_pesada_levantando": ("meio_mushi_16", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "bloquear_agachado_impacto": ("meio_mushi_17", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "palma_baixa_retorno": ("meio_mushi_21", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "contra_ataque_prep": ("meio_mushi_22", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "agachar_guarda_baixa": ("meio_mushi_23", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "bloquear_retorno": ("meio_mushi_24", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
}
SLOT_R36S = {
    "tonto_passos_lentos": ("tonto_b", "slot variante livre"),
    "andartras_passo_cruzado": ("andar3_b", "slot variante livre"),
    "cair_rolando_costas": ("cair_b", "slot variante livre"),
    "vitoria_bracos_abertos": ("vitoria_b", "slot variante livre"),
    "entrada_ajusta_gola": ("idle2_b", "slot variante livre"),
    "taunt_chama_mao": ("taunt_b", "slot variante livre"),
    "max_soltando_energia": ("especial_b", "slot variante livre"),
    "esquiva_giro_lateral": ("esquiva_b", "slot variante livre"),
    "levantar_mao_chao": ("levantar25_b", "slot variante livre"),
    "correr_passada_longa": ("correr_b", "slot variante livre"),
    "rec_aerea_giro": ("pular2_b", "slot variante livre"),
    "empurrao_retorno_palmas": ("dash4_b", "slot variante livre"),
    "chute_judo_retorno": ("chute2_c", "slot variante livre"),
    "andar_passo_longo": ("correr2_b", "slot variante livre"),
    "rolamento_entrada": ("esquiva_c", "slot variante livre"),
    "rasteira_retorno": ("agachar_c", "slot variante livre"),
    "chute_aereo_descendo": ("chute15_c", "slot variante livre"),
    "derrota_sentado": ("cair25_b", "slot variante livre"),
    "queda_pesada_levantando": ("especial15_c", "slot variante livre"),
    "bloquear_agachado_impacto": ("bloquear2_b", "slot variante livre"),
    "palma_baixa_retorno": ("soco25_c", "slot variante livre"),
    "contra_ataque_prep": ("hit_b", "slot variante livre"),
    "agachar_guarda_baixa": ("agachar2_c", "slot variante livre"),
    "bloquear_retorno": ("bloquear_c", "slot variante livre"),
}


def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
    """alvos: [(pose, Path destino, rotulo, ressalva)]."""
    feitos = 0
    pasta_backup.mkdir(parents=True, exist_ok=True)
    for pose, destino, rotulo, ressalva in alvos:
        chave = f"mushi/{rotulo}"
        atual = hashlib.md5(destino.read_bytes()).hexdigest()
        antes_reg = anteriores.get(chave)
        if antes_reg and antes_reg.get("depois") == atual:
            registros[chave] = antes_reg
            continue
        copia = pasta_backup / destino.name
        if not copia.exists():
            copia.write_bytes(destino.read_bytes())
        fonte = Image.open(MOBILE_MUSHI
                           / f"mu3_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"mu3_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.288.0 mu3_* Mushi (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo3-mushi-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-mushi-paridade-2026-12-26.json",
                     "historia-mushi-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("mushi/")}
    alvos = []
    for pose in POSES:
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) == 24
    idle = Image.open(gfx / "meio_mushi_10.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo3 3ds mushi: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"mushi/{SLOT_3DS[pose][0]}"]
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
    manifesto = base / "tools/triplo3-mushi-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-mushi-paridade-2026-12-26.json",
                     "historia-mushi-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("mushi/")}
    destino_dir = base / "gamedata/sprites/mushi/skin1"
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
        reg = registros[f"mushi/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((4, pose_idx), 1000))
        reg["permille_base"] = base_perm
        reg["ch"] = 4
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo3 r36s mushi: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"mushi/{SLOT_R36S[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"],
              reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"],
              "permille", reg["permille_base"], "->",
              reg["permille"])
    if feitos:
        partes = sorted((base / "tools").glob(
            "sprites-mushi-parte*.zip"))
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
                    z.write(p, f"gamedata/sprites/mushi/skin1/"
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
        sys.exit("uso: gerar_triplo3_mushi_paridade_2026_12_26.py "
                 "triplo3-3ds|triplo3-r36s")
