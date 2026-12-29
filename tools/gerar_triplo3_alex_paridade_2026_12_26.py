#!/usr/bin/env python3
"""Triplo3 Alex a3_* Mobile 0.286.0 -> 3DS/R36S. Slots var/meio livres 12+12 (restam 9 var + 2 meio), R36S slot variante livre, sem tocar levas anteriores, ticks/caixas intactos. 60%/40%, local sem subir. Uso: triplo3-3ds|triplo3-r36s"""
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
           / "triplo3-alex-2026-12-26/backups")

POSES = ('tonto_joelhos_bambos', 'cair_impacto_chao', 'andartras_ponta_pe', 'esquiva_mergulho_lateral', 'sumico_curto_saida', 'avanco_baixo_forte_saida', 'vitoria_punho_peito', 'entrada_apontando_publico', 'levantar_apoio_joelho', 'empurrao_recua', 'derrota_sentado', 'rolamento_entrada_ombro', 'taunt_riso_maos_cintura', 'max_disparo_corte', 'rasteira_varrida', 'chute_baixo_extensao', 'chute_aereo_prep', 'sumico_costas_saida', 'rec_aerea_giro', 'soco_aereo_subindo', 'avanco_baixo_saida', 'correr_contato_chao', 'andar_contato_calcanhar', 'apanhar_aereo_arqueado')

SLOT_3DS = {
    "tonto_joelhos_bambos": ("alex_var00", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "cair_impacto_chao": ("alex_var02", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "andartras_ponta_pe": ("alex_var03", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "esquiva_mergulho_lateral": ("alex_var05", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "sumico_curto_saida": ("alex_var06", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "avanco_baixo_forte_saida": ("alex_var10", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "vitoria_punho_peito": ("alex_var11", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "entrada_apontando_publico": ("alex_var16", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "levantar_apoio_joelho": ("alex_var20", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "empurrao_recua": ("alex_var21", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "derrota_sentado": ("alex_var25", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "rolamento_entrada_ombro": ("alex_var28", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "taunt_riso_maos_cintura": ("meio_alex_00", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "max_disparo_corte": ("meio_alex_01", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "rasteira_varrida": ("meio_alex_04", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "chute_baixo_extensao": ("meio_alex_05", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "chute_aereo_prep": ("meio_alex_06", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "sumico_costas_saida": ("meio_alex_13", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "rec_aerea_giro": ("meio_alex_15", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "soco_aereo_subindo": ("meio_alex_16", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "avanco_baixo_saida": ("meio_alex_21", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "correr_contato_chao": ("meio_alex_22", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "andar_contato_calcanhar": ("meio_alex_23", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "apanhar_aereo_arqueado": ("meio_alex_24", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
}
SLOT_R36S = {
    "tonto_joelhos_bambos": ("tonto_b", "slot variante livre"),
    "cair_impacto_chao": ("cair_b", "slot variante livre"),
    "andartras_ponta_pe": ("andar3_b", "slot variante livre"),
    "esquiva_mergulho_lateral": ("esquiva_b", "slot variante livre"),
    "sumico_curto_saida": ("dash2_c", "slot variante livre"),
    "avanco_baixo_forte_saida": ("dash3_c", "slot variante livre"),
    "vitoria_punho_peito": ("vitoria_b", "slot variante livre"),
    "entrada_apontando_publico": ("idle2_b", "slot variante livre"),
    "levantar_apoio_joelho": ("levantar25_b", "slot variante livre"),
    "empurrao_recua": ("bloquear_b", "slot variante livre"),
    "derrota_sentado": ("agachar_b", "slot variante livre"),
    "rolamento_entrada_ombro": ("esquiva_c", "slot variante livre"),
    "taunt_riso_maos_cintura": ("taunt_b", "slot variante livre"),
    "max_disparo_corte": ("especial_b", "slot variante livre"),
    "rasteira_varrida": ("agachar25_c", "slot variante livre"),
    "chute_baixo_extensao": ("chute2_b", "slot variante livre"),
    "chute_aereo_prep": ("pular2_b", "slot variante livre"),
    "sumico_costas_saida": ("especial2_b", "slot variante livre"),
    "rec_aerea_giro": ("pular2_c", "slot variante livre"),
    "soco_aereo_subindo": ("hit_b", "slot variante livre"),
    "avanco_baixo_saida": ("correr2_b", "slot variante livre"),
    "correr_contato_chao": ("correr_b", "slot variante livre"),
    "andar_contato_calcanhar": ("idle_b", "slot variante livre"),
    "apanhar_aereo_arqueado": ("hit2_b", "slot variante livre"),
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
                           / f"a3_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"a3_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.286.0 a3_* Alex (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo3-alex-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-alex-paridade-2026-12-26.json",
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
    print(f"triplo3 3ds alex: 24 poses mapeadas, "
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
    manifesto = base / "tools/triplo3-alex-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-alex-paridade-2026-12-26.json",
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
    print(f"triplo3 r36s alex: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo3-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo3-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo3_alex_paridade_2026_12_26.py "
                 "triplo3-3ds|triplo3-r36s")
