"""Triplo2 do Mushi (mu2_*, Mobile 0.268.0) -> 3DS/R36S.
Molde triplo2-alex: 24 poses mu2_* na imagem de slot livre da
familia semantica, sem tocar slot t_* (trava manifesto triplo),
sem token/clip/tick/caixa novo. Mushi so tinha leva t_*: livres
livres var/meio; usados 14 var + 10 meio. R36S mushi 187 PNG,
ch=4. Ressalvas: queda le puxada baixa, contra le agarrao alto. Sem aprovacao Guigo, 60%/40%, sem subir.
Uso: gerar_triplo2_mushi_paridade_2026_12_26.py triplo2-3ds|triplo2-r36s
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
               / "sprites/mushi/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo2-mushi-2026-12-26/backups")

POSES = "tonto_cambaleio andartras_guarda cair_girando vitoria_fala entrada_passo taunt_falando max_carga esquiva_desvio levantar_apoio correr_impulso rec_aerea_virando empurrao_palmas chute_judo_meio andar_passo rolamento_saida rasteira_judo_meio chute_aereo_mergulho derrota_joelhos queda_pesada_meio bloquear_agachado palma_baixa_meio contra_ataque_meio agachar_descendo bloquear_impacto".split()

SLOT_3DS = {
    "tonto_cambaleio": ("mushi_var26", "tonto_b", ""),
    "andartras_guarda": ("meio_mushi_09", "andar3_b", "passo pra tras em andar variante"),
    "cair_girando": ("mushi_var07", "cair_c", ""),
    "vitoria_fala": ("meio_mushi_18", "vitoria_c", ""),
    "entrada_passo": ("meio_mushi_20", "andar2_c", "entrada em andar variante"),
    "taunt_falando": ("mushi_var38", "taunt_b", ""),
    "max_carga": ("mushi_var19", "especial_c", "max em especial variante"),
    "esquiva_desvio": ("meio_mushi_10", "idle_b", "sem esquiva livre; desvio em idle variante"),
    "levantar_apoio": ("mushi_var09", "levantar_b", ""),
    "correr_impulso": ("meio_mushi_26", "correr15", ""),
    "rec_aerea_virando": ("mushi_var08", "pular_b", ""),
    "empurrao_palmas": ("meio_mushi_11", "taunt_c", "empurrao em taunt variante"),
    "chute_judo_meio": ("mushi_var53", "chute2_c", ""),
    "andar_passo": ("mushi_var27", "andar_b", ""),
    "rolamento_saida": ("meio_mushi_25", "levantar_c", "saida rolamento em levantar variante"),
    "rasteira_judo_meio": ("mushi_var12", "agachar_b", "rasteira em agachar variante"),
    "chute_aereo_mergulho": ("mushi_var22", "pular_c", ""),
    "derrota_joelhos": ("meio_mushi_14", "cair_c", "joelhos em cair variante"),
    "queda_pesada_meio": ("mushi_var40", "dedicada_b", "queda pesada em dedicada variante; le puxada baixa"),
    "bloquear_agachado": ("meio_mushi_12", "agachar_b", ""),
    "palma_baixa_meio": ("mushi_var24", "idle3_b", "palma baixa em idle variante"),
    "contra_ataque_meio": ("mushi_var28", "hit2_b", "contra em hit variante; le agarrao alto"),
    "agachar_descendo": ("meio_mushi_13", "meio13_livre", "agachar em slot meio livre"),
    "bloquear_impacto": ("mushi_var11", "var11_livre", "bloquear em slot var livre; punhos"),
}
SLOT_R36S = {
    "tonto_cambaleio": ("tonto3_b", ""),
    "andartras_guarda": ("andar_b", "passo pra tras em andar variante"),
    "cair_girando": ("cair15_c", ""),
    "vitoria_fala": ("vitoria25_b", ""),
    "entrada_passo": ("taunt15_c", "entrada em taunt variante"),
    "taunt_falando": ("taunt15_b", ""),
    "max_carga": ("especial_c", "max em especial variante"),
    "esquiva_desvio": ("esquiva3_b", ""),
    "levantar_apoio": ("levantar_b", ""),
    "correr_impulso": ("correr25_b", ""),
    "rec_aerea_virando": ("pular_b", ""),
    "empurrao_palmas": ("dash4_c", "empurrao em dash variante"),
    "chute_judo_meio": ("chute2_b", ""),
    "andar_passo": ("andar2_b", ""),
    "rolamento_saida": ("esquiva3_c", "saida rolamento em esquiva variante"),
    "rasteira_judo_meio": ("agachar15_b", "rasteira em agachar variante"),
    "chute_aereo_mergulho": ("chute3_b", ""),
    "derrota_joelhos": ("cair25_c", "joelhos em cair variante"),
    "queda_pesada_meio": ("especial2_b", "queda pesada em especial variante; le puxada baixa"),
    "bloquear_agachado": ("agachar25_b", ""),
    "palma_baixa_meio": ("soco2_b", ""),
    "contra_ataque_meio": ("hit2_b", "contra em hit variante; le agarrao alto"),
    "agachar_descendo": ("agachar_b", ""),
    "bloquear_impacto": ("bloquear_b", "punhos em vez de antebracos"),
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
        fonte = Image.open(MOBILE_PIU
                           / f"mu2_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"mu2_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.268.0 mu2_* Mushi (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo2-mushi-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot n2 pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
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
    idle = Image.open(gfx / "meio_mushi_10.png").convert("RGBA")  # idle_b
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo2 3ds mushi: 24 poses mapeadas, "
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
    manifesto = base / "tools/triplo2-mushi-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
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
                            larg.get((4, pose_idx), 1000))  # ch=4 mushi
        reg["permille_base"] = base_perm
        reg["ch"] = 4
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo2 r36s mushi: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo2-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo2-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo2_mushi_paridade_2026_12_26.py "
                 "triplo2-3ds|triplo2-r36s")
