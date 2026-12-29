"""Triplo 2 do Alex (a2_*, Mobile 0.266.0) -> 3DS/R36S.

Molde: gerar_triplo2_nuscas_paridade_2026_12_26.py: as 24 poses
a2_* do Alex entram na IMAGEM de um slot LIVRE da mesma familia
semantica (sem tocar slot das 264 t_* -- trava contra o manifesto
triplo), sem token/clip/tick/caixa/dano/save novo. Alex so tinha
a leva t_*: livres reais var/meio de sobra (19 var + 5 meio
ocupados pelos t_*); usados 15 var + 9 meio, nenhum slot derivado
f_* precisou. R36S alex segue 187 PNG (variantes _b/_c livres,
ch=5). Escala pela fracao de conteudo do canvas, pes na base do
slot; pose larga alarga o canvas ate 2,2x sem deformar (R36S:
permille LARG_POSE_LARGA ch=5 multiplicado pelo mesmo fator,
emitido no manifesto + tabela mesclada pra colar no main.c). So o
Alex; Jhonatan fora. Ressalvas das folhas: sumico com fantasmas
afterimage; taunt aponta; max aura grande; corte_costas de
costas; chute_baixo_prep generica. Folha gerada da referencia
aprovada: nao e desenho a mao nem igual ao video (60%/40%),
local sem subir. Manifesto:
tools/triplo2-alex-paridade-2026-12-26.json em cada repo;
reaplicar sem regenerar nao mexe (hash confere).
Uso: gerar_triplo2_alex_paridade_2026_12_26.py triplo2-3ds|triplo2-r36s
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
MOBILE_ALEX = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets"
               / "sprites/alex/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo2-alex-2026-12-26/backups")

POSES = ("tonto_cambaleio_lateral cair_girando_costas "
         "andartras_guarda_alta esquiva_desvio_baixo "
         "sumico_curto_meio avanco_baixo_forte_meio "
         "vitoria_aponta_ceu entrada_passo_dramatico "
         "levantar_giro_guarda empurrao_palmas "
         "derrota_joelhos_caindo rolamento_saida_guarda "
         "taunt_apontando max_carga_corte rasteira_giro_baixo "
         "chute_baixo_prep chute_aereo_mergulho "
         "sumico_costas_meio rec_aerea_virando "
         "soco_aereo_descendente avanco_baixo_meio "
         "correr_impulso_baixo soco_baixo_prep "
         "corte_costas_meio").split()

SLOT_3DS = {
    "tonto_cambaleio_lateral": ("alex_var26", "tonto_b", ""),
    "cair_girando_costas": ("alex_var07", "cair_c", ""),
    "andartras_guarda_alta": ("meio_alex_09", "andar3_b",
        "passo pra tras em andar variante; direcao so no jogo"),
    "esquiva_desvio_baixo": ("meio_alex_10", "idle_b",
        "sem esquiva livre; desvio baixo em idle variante"),
    "sumico_curto_meio": ("alex_var39", "dedicada_prep_b",
        "sumico em dedicada prep variante; fantasmas "
        "afterimage desenhados"),
    "avanco_baixo_forte_meio": ("alex_var18", "dedicada_b",
        "avanco forte em dedicada variante"),
    "vitoria_aponta_ceu": ("meio_alex_18", "vitoria_c", ""),
    "entrada_passo_dramatico": ("meio_alex_20", "andar2_c",
        "sem entrada livre; passo dramatico em andar variante"),
    "levantar_giro_guarda": ("alex_var09", "levantar_b", ""),
    "empurrao_palmas": ("meio_alex_11", "taunt_c",
        "sem empurrao livre; palmas em taunt variante"),
    "derrota_joelhos_caindo": ("meio_alex_14", "cair_c",
        "joelhos caindo em cair variante"),
    "rolamento_saida_guarda": ("meio_alex_25", "levantar_c",
        "saida do rolamento em levantar variante"),
    "taunt_apontando": ("alex_var38", "taunt_b",
        "aponta em vez de chamar com o dedo"),
    "max_carga_corte": ("alex_var19", "super_carga",
        "aura grande"),
    "rasteira_giro_baixo": ("alex_var12", "agachar_b",
        "varrida baixa em agachar variante"),
    "chute_baixo_prep": ("meio_alex_12", "agachar_b",
        "prep do chute baixo em agachar variante; joelho "
        "armado generico"),
    "chute_aereo_mergulho": ("alex_var53", "chute2_c", ""),
    "sumico_costas_meio": ("meio_alex_17", "taunt_d",
        "sem dedicada livre; sumico costas em taunt variante; "
        "fantasmas afterimage"),
    "rec_aerea_virando": ("alex_var08", "pular_b", ""),
    "soco_aereo_descendente": ("alex_var22", "pular_c",
        "sem soco livre; soco descendente em pular variante"),
    "avanco_baixo_meio": ("alex_var27", "andar_b",
        "avanco baixo em andar variante"),
    "correr_impulso_baixo": ("meio_alex_26", "correr15", ""),
    "soco_baixo_prep": ("alex_var24", "idle3_b",
        "sem soco livre; prep do soco baixo em idle variante"),
    "corte_costas_meio": ("alex_var41", "super_explosao",
        "corte costas em super variante; de costas pra camera"),
}
SLOT_R36S = {
    "tonto_cambaleio_lateral": ("tonto3_b", ""),
    "cair_girando_costas": ("cair15_c", ""),
    "andartras_guarda_alta": ("andar_b",
        "passo pra tras em andar variante; direcao so no jogo"),
    "esquiva_desvio_baixo": ("esquiva3_b", ""),
    "sumico_curto_meio": ("dash4_b",
        "sumico em dash variante; fantasmas afterimage"),
    "avanco_baixo_forte_meio": ("dash_b",
        "avanco forte em dash variante"),
    "vitoria_aponta_ceu": ("vitoria25_b", ""),
    "entrada_passo_dramatico": ("taunt15_c",
        "sem entrada livre; passo dramatico em taunt variante"),
    "levantar_giro_guarda": ("levantar_b", ""),
    "empurrao_palmas": ("dash4_c",
        "empurrao avancando em dash variante"),
    "derrota_joelhos_caindo": ("cair25_c",
        "joelhos caindo em cair variante"),
    "rolamento_saida_guarda": ("esquiva3_c",
        "saida do rolamento em esquiva variante"),
    "taunt_apontando": ("taunt15_b",
        "aponta em vez de chamar com o dedo"),
    "max_carga_corte": ("especial_c",
        "sem max livre; carga em especial variante; aura "
        "grande"),
    "rasteira_giro_baixo": ("agachar15_b",
        "varrida baixa em agachar variante"),
    "chute_baixo_prep": ("chute2_c",
        "prep do chute baixo em chute variante; joelho "
        "armado generico"),
    "chute_aereo_mergulho": ("chute3_b", ""),
    "sumico_costas_meio": ("especial15_c",
        "sumico costas em especial variante; fantasmas "
        "afterimage"),
    "rec_aerea_virando": ("pular_b", ""),
    "soco_aereo_descendente": ("soco25_c", ""),
    "avanco_baixo_meio": ("andar2_b",
        "avanco baixo em andar variante"),
    "correr_impulso_baixo": ("correr25_b", ""),
    "soco_baixo_prep": ("agachar25_b",
        "prep do soco baixo em agachar variante"),
    "corte_costas_meio": ("especial2_c",
        "corte costas em especial variante; de costas pra "
        "camera"),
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
                           / f"a2_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"a2_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.266.0 a2_* Alex (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo2-alex-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot n2 pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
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
    idle = Image.open(gfx / "meio_alex_10.png").convert("RGBA")  # idle_b
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo2 3ds alex: 24 poses mapeadas, "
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
    manifesto = base / "tools/triplo2-alex-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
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
                            larg.get((5, pose_idx), 1000))  # ch=5 alex
        reg["permille_base"] = base_perm
        reg["ch"] = 5
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo2 r36s alex: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo2-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo2-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo2_alex_paridade_2026_12_26.py "
                 "triplo2-3ds|triplo2-r36s")
