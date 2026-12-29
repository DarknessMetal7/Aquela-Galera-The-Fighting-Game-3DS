"""Triplo2 do Piu (p2_*, Mobile 0.267.0) -> 3DS/R36S.
Molde triplo2-alex: 24 poses p2_* na imagem de slot livre da
familia semantica, sem tocar slot t_* (trava manifesto triplo),
sem token/clip/tick/caixa novo. Piu so tinha leva t_*: livres
35 var + 24 meio; usados 15 var + 9 meio. R36S piu 187 PNG,
ch=3. Ressalvas: recuo le queda, chute aereo cordao pendurado,
notas roxas pos-despill. Sem aprovacao Guigo, 60%/40%, sem subir.
Uso: gerar_triplo2_piu_paridade_2026_12_26.py triplo2-3ds|triplo2-r36s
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
MOBILE_PIU = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets"
               / "sprites/piu/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo2-piu-2026-12-26/backups")

POSES = ("andartras_guarda esquiva_desvio_baixo cair_girando "
         "tonto_cambaleio vitoria_aponta_rima rodado_curto_meio "
         "levantar_giro derrota_joelhos rolamento_saida "
         "recuo_tropecando rodado_forte_meio esforco_carga "
         "max_carga beat_final_meio rec_aerea_virando "
         "correr_impulso taunt_apontando entrada_passo "
         "rasteira_giro chute_aereo_mergulho apanhar_aereo "
         "agachar_descendo empurrao_palmas "
         "chute_rodado_meio").split()

SLOT_3DS = {
    "andartras_guarda": ("meio_piu_09", "andar3_b", "passo pra tras em andar variante"),
    "esquiva_desvio_baixo": ("meio_piu_10", "idle_b", "sem esquiva livre; desvio em idle variante"),
    "cair_girando": ("piu_var07", "cair_c", ""),
    "tonto_cambaleio": ("piu_var26", "tonto_b", ""),
    "vitoria_aponta_rima": ("meio_piu_18", "vitoria_c", ""),
    "rodado_curto_meio": ("piu_var39", "dedicada_prep_b", "rodado em dedicada prep variante; notas roxas"),
    "levantar_giro": ("piu_var09", "levantar_b", ""),
    "derrota_joelhos": ("meio_piu_14", "cair_c", "joelhos em cair variante"),
    "rolamento_saida": ("meio_piu_25", "levantar_c", "saida rolamento em levantar variante"),
    "recuo_tropecando": ("piu_var27", "andar_b", "recuo em andar variante; le queda pra tras"),
    "rodado_forte_meio": ("piu_var18", "dedicada_b", "rodado forte em dedicada variante"),
    "esforco_carga": ("piu_var24", "idle3_b", "esforco em idle variante"),
    "max_carga": ("piu_var19", "especial_c", "max em especial variante; notas roxas"),
    "beat_final_meio": ("piu_var41", "super_explosao", "beat final em super variante; notas roxas"),
    "rec_aerea_virando": ("piu_var08", "pular_b", ""),
    "correr_impulso": ("meio_piu_26", "correr15", ""),
    "taunt_apontando": ("piu_var38", "taunt_b", ""),
    "entrada_passo": ("meio_piu_20", "andar2_c", "entrada em andar variante"),
    "rasteira_giro": ("piu_var12", "agachar_b", "rasteira em agachar variante"),
    "chute_aereo_mergulho": ("piu_var22", "pular_c", "chute aereo em pular variante; cordao pendurado"),
    "apanhar_aereo": ("piu_var28", "hit2_b", ""),
    "agachar_descendo": ("meio_piu_12", "agachar_b", ""),
    "empurrao_palmas": ("meio_piu_11", "taunt_c", "empurrao em taunt variante"),
    "chute_rodado_meio": ("piu_var51", "var51_livre", "sem chute livre (var29/var53 t_*); slot var livre"),
}
SLOT_R36S = {
    "andartras_guarda": ("andar_b", "passo pra tras em andar variante"),
    "esquiva_desvio_baixo": ("esquiva3_b", ""),
    "cair_girando": ("cair15_c", ""),
    "tonto_cambaleio": ("tonto3_b", ""),
    "vitoria_aponta_rima": ("vitoria25_b", ""),
    "rodado_curto_meio": ("especial_b", "rodado em especial variante; notas roxas"),
    "levantar_giro": ("levantar_b", ""),
    "derrota_joelhos": ("cair25_c", "joelhos em cair variante"),
    "rolamento_saida": ("esquiva3_c", "saida rolamento em esquiva variante"),
    "recuo_tropecando": ("andar2_b", "recuo em andar variante; le queda pra tras"),
    "rodado_forte_meio": ("especial2_b", "rodado forte em especial variante"),
    "esforco_carga": ("idle3_b", "esforco em idle variante"),
    "max_carga": ("especial_c", "max em especial variante; notas roxas"),
    "beat_final_meio": ("especial2_c", "beat final em especial variante; notas roxas"),
    "rec_aerea_virando": ("pular_b", ""),
    "correr_impulso": ("correr25_b", ""),
    "taunt_apontando": ("taunt15_b", ""),
    "entrada_passo": ("taunt15_c", "entrada em taunt variante"),
    "rasteira_giro": ("agachar15_b", "rasteira em agachar variante"),
    "chute_aereo_mergulho": ("chute3_b", "cordao pendurado pelo lean"),
    "apanhar_aereo": ("hit2_b", ""),
    "agachar_descendo": ("agachar25_b", ""),
    "empurrao_palmas": ("dash4_c", "empurrao em dash variante"),
    "chute_rodado_meio": ("chute2_c", ""),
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
                           / f"p2_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"p2_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.267.0 p2_* Piu (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo2-piu-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot n2 pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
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
    idle = Image.open(gfx / "meio_piu_10.png").convert("RGBA")  # idle_b
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo2 3ds piu: 24 poses mapeadas, "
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
    manifesto = base / "tools/triplo2-piu-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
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
                            larg.get((3, pose_idx), 1000))  # ch=3 piu
        reg["permille_base"] = base_perm
        reg["ch"] = 3
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo2 r36s piu: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo2-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo2-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo2_piu_paridade_2026_12_26.py "
                 "triplo2-3ds|triplo2-r36s")
