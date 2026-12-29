#!/usr/bin/env python3
"""Triplo 7 do Darkness (r_*, Mobile 0.314.0) -> 3DS/R36S.
Molde triplo6: poses r_* entram na imagem de slot livre/derivado
sem tocar levas anteriores (trava manifestos), sem token/clip/
tick/caixa/dano/save novo. 3DS: so 19 slots darkness_f livres
(f52-f71/f191); 5 poses sem slot ficam pra frente de atlas novo,
declarado. R36S: 12 slots livres utilizaveis (bases idle/soco15/
card/taunt/vitoria/soco preservadas por pinos); 11 sem slot, declarado. Escala fracao conteudo,
pes na base, canvas larga ate 2,2x, LARG mesclada. Folha gerada
opcao D, nao desenho a mao (60%/40%), local sem subir.
Uso: gerar_triplo7_darkness_paridade_2026_12_27.py triplo7-3ds|triplo7-r36s
"""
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
MOBILE_GUIGO = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets"
                / "sprites/guigo/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo7-darkness-2026-12-27/backups")

POSES = ('entrada_bracos_cruzados', 'taunt_chamando_garra', 'vitoria_bracos_cruzados', 'tonto_bambaleia_garras', 'derrota_ajoelha_garras_chao', 'andar_passo_garras', 'andar_tras_passo_garras', 'correr_passada_garras', 'pular_subindo_garras', 'rolamento_meio_garras', 'esquiva_saida_sentado', 'cair_costas_garras', 'levantar_joelho_garra_chao', 'rec_aerea_pouso_garras', 'max_carga_aura_roxa', 'dash_frente_passo_garras', 'virar_passo_garras', 'freada_poeira_garras', 'garra_cruzada_prep', 'garra_gancho_prep', 'garra_aerea_prep', 'garra_descendente_prep', 'garra_largo_prep', 'especial_saida_garra')

# pose z_* -> (arquivo slot 3DS, semantica do slot, ressalva)
# darkness: var 61 + meio 28, 72 ocupados t/x/y, 17 livres + 7 f_*
SLOT_3DS = {'entrada_bracos_cruzados': ('darkness_f52', 'transicao_derivada', 'DERIVADO f_* livre; semantica aproximada'), 'tonto_bambaleia_garras': ('darkness_f55', 'transicao_derivada', 'DERIVADO f_* livre; semantica aproximada'), 'derrota_ajoelha_garras_chao': ('darkness_f56', 'transicao_derivada', 'DERIVADO f_* livre; semantica aproximada'), 'andar_passo_garras': ('darkness_f59', 'transicao_derivada', 'DERIVADO f_* livre; semantica aproximada'), 'andar_tras_passo_garras': ('darkness_f60', 'transicao_derivada', 'DERIVADO f_* livre; semantica aproximada'), 'correr_passada_garras': ('darkness_f61', 'transicao_derivada', 'DERIVADO f_* livre; semantica aproximada'), 'pular_subindo_garras': ('darkness_f62', 'transicao_derivada', 'DERIVADO f_* livre; semantica aproximada'), 'rolamento_meio_garras': ('darkness_f63', 'transicao_derivada', 'DERIVADO f_* livre; semantica aproximada'), 'esquiva_saida_sentado': ('darkness_f64', 'transicao_derivada', 'DERIVADO f_* livre; semantica aproximada'), 'cair_costas_garras': ('darkness_f65', 'transicao_derivada', 'DERIVADO f_* livre; semantica aproximada'), 'rec_aerea_pouso_garras': ('darkness_f67', 'transicao_derivada', 'DERIVADO f_* livre; semantica aproximada'), 'max_carga_aura_roxa': ('darkness_f68', 'transicao_derivada', 'DERIVADO f_* livre; semantica aproximada'), 'virar_passo_garras': ('darkness_f70', 'transicao_derivada', 'DERIVADO f_* livre; semantica aproximada'), 'freada_poeira_garras': ('darkness_f71', 'transicao_derivada', 'DERIVADO f_* livre; semantica aproximada'), 'garra_cruzada_prep': ('darkness_f191', 'transicao_derivada', 'DERIVADO f_* livre; semantica aproximada')}
# pose z_* -> (slot R36S, ressalva); variantes _b/_c/_d livres
SLOT_R36S = {'entrada_bracos_cruzados': ('especial25', 'slot livre da familia/base semantica'), 'tonto_bambaleia_garras': ('tonto3', 'slot livre da familia/base semantica'), 'derrota_ajoelha_garras_chao': ('hit15', 'slot livre da familia/base semantica'), 'andar_passo_garras': ('correr3', 'slot livre da familia/base semantica'), 'andar_tras_passo_garras': ('pular25', 'slot livre da familia/base semantica'), 'correr_passada_garras': ('correr', 'slot livre da familia/base semantica'), 'pular_subindo_garras': ('pular', 'slot livre da familia/base semantica'), 'rolamento_meio_garras': ('pular2', 'slot livre da familia/base semantica'), 'esquiva_saida_sentado': ('soco25', 'slot livre da familia/base semantica'), 'cair_costas_garras': ('especial2', 'slot livre da familia/base semantica'), 'rec_aerea_pouso_garras': ('especial', 'slot livre da familia/base semantica'), 'max_carga_aura_roxa': ('chute', 'slot livre da familia/base semantica'), 'dash_frente_passo_garras': ('soco', 'slot livre da familia/base semantica')}


def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
    """alvos: [(pose, Path destino, rotulo, ressalva)]."""
    feitos = 0
    pasta_backup.mkdir(parents=True, exist_ok=True)
    for pose, destino, rotulo, ressalva in alvos:
        chave = f"guigo/{rotulo}"
        atual = hashlib.md5(destino.read_bytes()).hexdigest()
        antes_reg = anteriores.get(chave)
        if antes_reg and antes_reg.get("depois") == atual:
            registros[chave] = antes_reg
            continue
        copia = pasta_backup / destino.name
        if not copia.exists():
            copia.write_bytes(destino.read_bytes())
        fonte = Image.open(MOBILE_GUIGO
                           / f"r_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"r_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.314.0 r_* Darkness (24 poses; parcial 3DS/R36S sem slot)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo7-darkness-paridade-2026-12-27.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-paridade-2026-12-26.json",
                     "triplo3-darkness-paridade-2026-12-26.json",
                     "triplo4-darkness-paridade-2026-12-26.json",
                     "historia-darkness-paridade-2026-12-26.json",
                     "triplo5-darkness-paridade-2026-12-26.json",
                     "triplo6-darkness-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("guigo/")}
    alvos = []
    for pose in SLOT_3DS:
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) == len(SLOT_3DS)
    idle = Image.open(gfx / "darkness_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo7 3ds darkness: {len(SLOT_3DS)}/24 poses mapeadas (5 sem slot), "
          f"{feitos} slots regravados")
    for pose in SLOT_3DS:
        reg = registros[f"guigo/{SLOT_3DS[pose][0]}"]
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
    manifesto = base / "tools/triplo7-darkness-paridade-2026-12-27.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-paridade-2026-12-26.json",
                     "triplo3-darkness-paridade-2026-12-26.json",
                     "triplo4-darkness-paridade-2026-12-26.json",
                     "historia-darkness-paridade-2026-12-26.json",
                     "triplo5-darkness-paridade-2026-12-26.json",
                     "triplo6-darkness-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("guigo/")}
    destino_dir = base / "gamedata/sprites/guigo/skin1"
    alvos = []
    for pose in SLOT_R36S:
        rotulo, ressalva = SLOT_R36S[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, destino_dir / f"{rotulo}.png",
                      rotulo, ressalva))
    assert len({a[2] for a in alvos}) == len(SLOT_R36S)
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
        reg = registros[f"guigo/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((0, pose_idx), 1000))
        reg["permille_base"] = base_perm
        reg["ch"] = 0
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo7 r36s guigo: {len(SLOT_R36S)}/24 poses mapeadas (12 sem slot), "
          f"{feitos} slots regravados")
    for pose in SLOT_R36S:
        reg = registros[f"guigo/{SLOT_R36S[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"],
              reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"],
              "permille", reg["permille_base"], "->",
              reg["permille"])
    if feitos:
        partes = sorted((base / "tools").glob(
            "sprites-guigo-parte*.zip"))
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
                    z.write(p, f"gamedata/sprites/guigo/skin1/"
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
    if sys.argv[1:] == ["triplo7-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo7-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo7_darkness_paridade_2026_12_27.py "
                 "triplo7-3ds|triplo7-r36s")
