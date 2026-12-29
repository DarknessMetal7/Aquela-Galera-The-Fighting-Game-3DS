"""Triplo 6 do Batuta (bt6_*, Mobile 0.304.0) -> 3DS/R36S.
Molde triplo6 Darkness. 3DS: 20 slots derivados batuta_f* livres;
atlas esgotado, 4 poses ativas (soco_baixo/rasteira/recuo/especial)
sem slot no 3DS, declaradas, frente de atlas novo. R36S rodolpho
segue 187 PNG, 24/24 em slot livre, ch=1. Sem token/clip/tick/
caixa/dano/save novo, sem tocar levas anteriores (trava manifestos
rodolpho). Folha gerada da folha D, nao desenho a mao (60%/40%),
local sem subir. Uso: gerar_triplo6_batuta_paridade_2026_12_26.py triplo6-3ds|triplo6-r36s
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
                / "sprites/rodolpho/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo6-batuta-2026-12-26/backups")

POSES = ('bloquear_punhos_cruzados', 'bloquear_agachado_punhos', 'agachar_descendo_mao_chao', 'impacto_guarda_recua', 'impacto_guarda_agachado_recua', 'apanhar_cabeca_tras', 'apanhar_aereo_arqueado', 'esquiva_deslize_baixo', 'rec_aerea_giro', 'dash_tras_passo', 'pouso_agachado_mao_chao', 'pouso_joelhos_dobrados', 'entrar_guarda_passo', 'sair_guarda_relaxa', 'entrar_guarda_agachado', 'sair_guarda_agachado_sobe', 'subir_agachado_pe', 'descer_pe_agachado', 'pre_pulo_enrolado', 'idle_respira_punhos', 'soco_baixo_prep', 'rasteira_prep_mao_chao', 'recuo_guarda_passo', 'especial_prep_punho')

# pose z_* -> (arquivo slot 3DS, semantica do slot, ressalva)
# darkness: var 61 + meio 28, 72 ocupados t/x/y, 17 livres + 7 f_*
SLOT_3DS = {
    "bloquear_punhos_cruzados": ("batuta_f25", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "bloquear_agachado_punhos": ("batuta_f26", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "agachar_descendo_mao_chao": ("batuta_f27", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "impacto_guarda_recua": ("batuta_f28", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "impacto_guarda_agachado_recua": ("batuta_f29", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "apanhar_cabeca_tras": ("batuta_f33", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "apanhar_aereo_arqueado": ("batuta_f35", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "esquiva_deslize_baixo": ("batuta_f38", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "rec_aerea_giro": ("batuta_f60", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "dash_tras_passo": ("batuta_f61", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "pouso_agachado_mao_chao": ("batuta_f62", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "pouso_joelhos_dobrados": ("batuta_f63", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "entrar_guarda_passo": ("batuta_f64", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "sair_guarda_relaxa": ("batuta_f65", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "entrar_guarda_agachado": ("batuta_f66", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "sair_guarda_agachado_sobe": ("batuta_f67", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "subir_agachado_pe": ("batuta_f68", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "descer_pe_agachado": ("batuta_f69", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "pre_pulo_enrolado": ("batuta_f70", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "idle_respira_punhos": ("batuta_f71", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
}
# pose z_* -> (slot R36S, ressalva); variantes _b/_c/_d livres
SLOT_R36S = {
    "bloquear_punhos_cruzados": ("tonto2_c", "slot livre da familia/base semantica"),
    "bloquear_agachado_punhos": ("agachar2_c", "slot livre da familia/base semantica"),
    "agachar_descendo_mao_chao": ("agachar25_c", "slot livre da familia/base semantica"),
    "impacto_guarda_recua": ("dash4", "slot livre da familia/base semantica"),
    "impacto_guarda_agachado_recua": ("agachar15", "slot livre da familia/base semantica"),
    "apanhar_cabeca_tras": ("hit", "slot livre da familia/base semantica"),
    "apanhar_aereo_arqueado": ("hit15", "slot livre da familia/base semantica"),
    "esquiva_deslize_baixo": ("dash", "slot livre da familia/base semantica"),
    "rec_aerea_giro": ("pular2", "slot livre da familia/base semantica"),
    "dash_tras_passo": ("dash2", "slot livre da familia/base semantica"),
    "pouso_agachado_mao_chao": ("correr3_b", "slot livre da familia/base semantica"),
    "pouso_joelhos_dobrados": ("agachar25", "slot livre da familia/base semantica"),
    "entrar_guarda_passo": ("cair2", "slot livre da familia/base semantica"),
    "sair_guarda_relaxa": ("correr15", "slot livre da familia/base semantica"),
    "entrar_guarda_agachado": ("chute2", "slot livre da familia/base semantica"),
    "sair_guarda_agachado_sobe": ("correr2", "slot livre da familia/base semantica"),
    "subir_agachado_pe": ("correr25", "slot livre da familia/base semantica"),
    "descer_pe_agachado": ("correr3", "slot livre da familia/base semantica"),
    "pre_pulo_enrolado": ("pular15", "slot livre da familia/base semantica"),
    "idle_respira_punhos": ("idle3_c", "slot livre da familia/base semantica"),
    "soco_baixo_prep": ("soco15", "slot livre da familia/base semantica"),
    "rasteira_prep_mao_chao": ("chute3", "slot livre da familia/base semantica"),
    "recuo_guarda_passo": ("dash3", "slot livre da familia/base semantica"),
    "especial_prep_punho": ("especial15", "slot livre da familia/base semantica"),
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
        fonte = Image.open(MOBILE_GUIGO
                           / f"bt6_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"bt6_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.304.0 bt6_* Batuta (24 poses; 3DS 20/24 atlas esgotado)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo6-batuta-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for man_t in sorted((base / "tools").glob("*paridade*.json")):
        if "triplo6-batuta" in man_t.name: continue
        nome_man = man_t.name
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("rodolpho/")}
    alvos = []
    for pose in SLOT_3DS:
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) == 20
    idle = Image.open(gfx / "batuta_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo6 3ds batuta: 20/24 poses mapeadas (atlas esgotado), "
          f"{feitos} slots regravados")
    for pose in SLOT_3DS:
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
    manifesto = base / "tools/triplo6-batuta-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for man_t in sorted((base / "tools").glob("*paridade*.json")):
        if "triplo6-batuta" in man_t.name: continue
        nome_man = man_t.name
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
    print(f"triplo6 r36s rodolpho: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo6-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo6-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo6_batuta_paridade_2026_12_26.py "
                 "triplo6-3ds|triplo6-r36s")
