#!/usr/bin/env python3
"""Triplo5 Batuta k_* Mobile 0.284.0 -> 3DS/R36S. Slots derivados livres batuta_f00-f17/f19-f24 (f18 ocupado), R36S slot familia livre, sem tocar levas anteriores, ticks/caixas intactos. 60%/40%, local sem subir. Uso: triplo5-3ds|triplo5-r36s"""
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
MOBILE_RODOLPHO = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets"
                / "sprites/rodolpho/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo5-batuta-2026-12-26/backups")

POSES = ('tonto_balanco_frente', 'tonto_balanco_tras', 'andartras_passo_cruzado', 'andartras_guarda_baixa', 'virar_meio_perfil', 'virar_completa_punho', 'rolar_entrada_ombro', 'rolar_meio_costas', 'rolar_saida_agachado', 'ko_caindo_joelhos', 'ko_deitado_lado', 'derrota_sentado', 'entrada_passo_pesado', 'entrada_bracos_cruzados', 'entrada_punho_alto', 'vitoria_bracos_abertos', 'vitoria_costas', 'vitoria_ajoelhado_punho_chao', 'onda_prep_baixa', 'onda_disparo', 'onda_recupera', 'sismico_prep_alta', 'sismico_impacto_chao', 'sismico_recupera')

# pose z_* -> (arquivo slot 3DS, semantica do slot, ressalva)
# darkness: var 61 + meio 28, 72 ocupados t/x/y, 17 livres + 7 f_*
SLOT_3DS = {
    "tonto_balanco_frente": ("batuta_f00", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "tonto_balanco_tras": ("batuta_f01", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "andartras_passo_cruzado": ("batuta_f02", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "andartras_guarda_baixa": ("batuta_f03", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "virar_meio_perfil": ("batuta_f04", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "virar_completa_punho": ("batuta_f05", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "rolar_entrada_ombro": ("batuta_f06", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "rolar_meio_costas": ("batuta_f07", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "rolar_saida_agachado": ("batuta_f08", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "ko_caindo_joelhos": ("batuta_f09", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "ko_deitado_lado": ("batuta_f10", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "derrota_sentado": ("batuta_f11", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "entrada_passo_pesado": ("batuta_f12", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "entrada_bracos_cruzados": ("batuta_f13", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "entrada_punho_alto": ("batuta_f14", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "vitoria_bracos_abertos": ("batuta_f15", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "vitoria_costas": ("batuta_f16", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "vitoria_ajoelhado_punho_chao": ("batuta_f17", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "onda_prep_baixa": ("batuta_f19", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "onda_disparo": ("batuta_f20", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "onda_recupera": ("batuta_f21", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "sismico_prep_alta": ("batuta_f22", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "sismico_impacto_chao": ("batuta_f23", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "sismico_recupera": ("batuta_f24", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
}
# pose z_* -> (slot R36S, ressalva); variantes _b/_c/_d livres
SLOT_R36S = {
    "tonto_balanco_frente": ("tonto", "slot da familia livre"),
    "tonto_balanco_tras": ("tonto2", "slot da familia livre"),
    "andartras_passo_cruzado": ("andar2", "slot da familia livre"),
    "andartras_guarda_baixa": ("andar3", "slot da familia livre"),
    "virar_meio_perfil": ("idle2", "slot da familia livre"),
    "virar_completa_punho": ("idle3", "slot da familia livre"),
    "rolar_entrada_ombro": ("esquiva", "slot da familia livre"),
    "rolar_meio_costas": ("esquiva2", "slot da familia livre"),
    "rolar_saida_agachado": ("esquiva3", "slot da familia livre"),
    "ko_caindo_joelhos": ("bloquear_e", "slot da familia livre"),
    "ko_deitado_lado": ("agachar_e", "slot da familia livre"),
    "derrota_sentado": ("cair15", "slot da familia livre"),
    "entrada_passo_pesado": ("correr_d", "slot da familia livre"),
    "entrada_bracos_cruzados": ("idle", "slot da familia livre"),
    "entrada_punho_alto": ("taunt2_b", "slot da familia livre"),
    "vitoria_bracos_abertos": ("taunt2_c", "slot da familia livre"),
    "vitoria_costas": ("vitoria2", "slot da familia livre"),
    "vitoria_ajoelhado_punho_chao": ("vitoria25", "slot da familia livre"),
    "onda_prep_baixa": ("agachar", "slot da familia livre"),
    "onda_disparo": ("especial", "slot da familia livre"),
    "onda_recupera": ("especial2", "slot da familia livre"),
    "sismico_prep_alta": ("soco", "slot da familia livre"),
    "sismico_impacto_chao": ("soco2", "slot da familia livre"),
    "sismico_recupera": ("correr_e", "slot da familia livre"),
}


def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
    """alvos: [(pose, Path destino, rotulo, ressalva)]."""
    feitos = 0
    pasta_backup.mkdir(parents=True, exist_ok=True)
    for pose, destino, rotulo, ressalva in alvos:
        chave = f"rodolpho/{rotulo}"
        atual = hashlib.md5(destino.read_bytes()).hexdigest()
        antes_reg = anteriores.get(chave)
        if antes_reg and antes_reg.get("depois") == atual:
            registros[chave] = antes_reg
            continue
        copia = pasta_backup / destino.name
        if not copia.exists():
            copia.write_bytes(destino.read_bytes())
        fonte = Image.open(MOBILE_RODOLPHO
                           / f"k_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"k_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.284.0 k_* Batuta (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo5-batuta-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-paridade-2026-12-26.json",
                     "triplo2-batuta-paridade-2026-12-26.json",
                     "triplo3-batuta-paridade-2026-12-26.json",
                     "triplo4-batuta-paridade-2026-12-26.json",
                     "historia-batuta-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("rodolpho/")}
    alvos = []
    for pose in POSES:
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) == 24
    idle = Image.open(gfx / "batuta_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo5 3ds batuta: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"rodolpho/{SLOT_3DS[pose][0]}"]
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
    manifesto = base / "tools/triplo5-batuta-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-paridade-2026-12-26.json",
                     "triplo2-batuta-paridade-2026-12-26.json",
                     "triplo3-batuta-paridade-2026-12-26.json",
                     "triplo4-batuta-paridade-2026-12-26.json",
                     "historia-batuta-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("rodolpho/")}
    destino_dir = base / "gamedata/sprites/rodolpho/skin1"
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
        reg = registros[f"rodolpho/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((1, pose_idx), 1000))
        reg["permille_base"] = base_perm
        reg["ch"] = 1
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo5 r36s rodolpho: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"rodolpho/{SLOT_R36S[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"],
              reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"],
              "permille", reg["permille_base"], "->",
              reg["permille"])
    if feitos:
        partes = sorted((base / "tools").glob(
            "sprites-rodolpho-parte*.zip"))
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
                    z.write(p, f"gamedata/sprites/rodolpho/skin1/"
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
        sys.exit("uso: gerar_triplo5_batuta_paridade_2026_12_26.py "
                 "triplo5-3ds|triplo5-r36s")
