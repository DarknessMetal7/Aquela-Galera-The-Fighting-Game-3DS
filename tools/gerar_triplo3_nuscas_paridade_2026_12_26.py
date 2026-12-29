#!/usr/bin/env python3
"""Triplo3 Nuscas n3_* Mobile 0.285.0 -> 3DS/R36S. Slots var/meio livres 12+12 (restam 8 var + 2 meio), R36S slot variante livre, sem tocar levas anteriores, ticks/caixas intactos. 60%/40%, local sem subir. Uso: triplo3-3ds|triplo3-r36s"""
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
           / "triplo3-nuscas-2026-12-26/backups")

POSES = ('esquiva_entrada_baixa', 'esquiva_saida_guarda', 'tonto_balanco_frente', 'tonto_balanco_tras', 'cair_impacto_costas', 'cair_quique_lado', 'rolamento_entrada_ombro', 'rolamento_meio_costas', 'andartras_passo_cruzado', 'andartras_guarda_baixa', 'taunt_riso_mao_barriga', 'taunt_chamando_desafia', 'super_giro_prep_baixo', 'super_giro_extensao_folhas', 'vitoria_bracos_abertos', 'vitoria_ajoelhado_mao_chao', 'levantar_apoio_mao', 'derrota_joelhos_cabeca_baixa', 'entrada_caminhando', 'entrada_bracos_cruzados', 'virar_meio_perfil', 'virar_completa_guarda', 'giro_recuo_meio_costas', 'chute_rodado_forte_prep')

# pose z_* -> (arquivo slot 3DS, semantica do slot, ressalva)
# darkness: var 61 + meio 28, 72 ocupados t/x/y, 17 livres + 7 f_*
SLOT_3DS = {
    "esquiva_entrada_baixa": ("nuscas_var00", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "esquiva_saida_guarda": ("nuscas_var02", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "tonto_balanco_frente": ("nuscas_var03", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "tonto_balanco_tras": ("nuscas_var05", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "cair_impacto_costas": ("nuscas_var06", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "cair_quique_lado": ("nuscas_var10", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "rolamento_entrada_ombro": ("nuscas_var11", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "rolamento_meio_costas": ("nuscas_var16", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "andartras_passo_cruzado": ("nuscas_var20", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "andartras_guarda_baixa": ("nuscas_var21", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "taunt_riso_mao_barriga": ("nuscas_var25", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "taunt_chamando_desafia": ("nuscas_var32", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "super_giro_prep_baixo": ("meio_nuscas_00", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "super_giro_extensao_folhas": ("meio_nuscas_01", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "vitoria_bracos_abertos": ("meio_nuscas_04", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "vitoria_ajoelhado_mao_chao": ("meio_nuscas_05", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "levantar_apoio_mao": ("meio_nuscas_06", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "derrota_joelhos_cabeca_baixa": ("meio_nuscas_11", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "entrada_caminhando": ("meio_nuscas_13", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "entrada_bracos_cruzados": ("meio_nuscas_15", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "virar_meio_perfil": ("meio_nuscas_16", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "virar_completa_guarda": ("meio_nuscas_17", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "giro_recuo_meio_costas": ("meio_nuscas_21", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
    "chute_rodado_forte_prep": ("meio_nuscas_22", "var_meio_livre", "slot var/meio livre; semantica aproximada"),
}
# pose z_* -> (slot R36S, ressalva); variantes _b/_c/_d livres
SLOT_R36S = {
    "esquiva_entrada_baixa": ("esquiva_b", "slot variante livre"),
    "esquiva_saida_guarda": ("esquiva_c", "slot variante livre"),
    "tonto_balanco_frente": ("tonto_b", "slot variante livre"),
    "tonto_balanco_tras": ("tonto_c", "slot variante livre"),
    "cair_impacto_costas": ("cair_b", "slot variante livre"),
    "cair_quique_lado": ("cair_c", "slot variante livre"),
    "rolamento_entrada_ombro": ("esquiva2_b", "slot variante livre"),
    "rolamento_meio_costas": ("dash2_c", "slot variante livre"),
    "andartras_passo_cruzado": ("andar3_b", "slot variante livre"),
    "andartras_guarda_baixa": ("bloquear_b", "slot variante livre"),
    "taunt_riso_mao_barriga": ("taunt_b", "slot variante livre"),
    "taunt_chamando_desafia": ("taunt2_b", "slot variante livre"),
    "super_giro_prep_baixo": ("especial2_c", "slot variante livre"),
    "super_giro_extensao_folhas": ("chute3_b", "slot variante livre"),
    "vitoria_bracos_abertos": ("vitoria_b", "slot variante livre"),
    "vitoria_ajoelhado_mao_chao": ("agachar_b", "slot variante livre"),
    "levantar_apoio_mao": ("levantar25_b", "slot variante livre"),
    "derrota_joelhos_cabeca_baixa": ("agachar_c", "slot variante livre"),
    "entrada_caminhando": ("correr_b", "slot variante livre"),
    "entrada_bracos_cruzados": ("idle2_b", "slot variante livre"),
    "virar_meio_perfil": ("virar_b", "slot variante livre"),
    "virar_completa_guarda": ("virar2_b", "slot variante livre"),
    "giro_recuo_meio_costas": ("dash3_c", "slot variante livre"),
    "chute_rodado_forte_prep": ("chute2_b", "slot variante livre"),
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
                           / f"n3_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"n3_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.285.0 n3_* Nuscas (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo3-nuscas-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-nuscas-paridade-2026-12-26.json",
                     "historia-nuscas-paridade-2026-12-26.json"):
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
    idle = Image.open(gfx / "meio_nuscas_10.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo3 3ds nuscas: 24 poses mapeadas, "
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
    manifesto = base / "tools/triplo3-nuscas-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-nuscas-paridade-2026-12-26.json",
                     "historia-nuscas-paridade-2026-12-26.json"):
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
                            larg.get((2, pose_idx), 1000))
        reg["permille_base"] = base_perm
        reg["ch"] = 2
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo3 r36s nuscas: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo3-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo3-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo3_nuscas_paridade_2026_12_26.py "
                 "triplo3-3ds|triplo3-r36s")
