"""Triplo2 do Sombra (so2_*, Mobile 0.269.0) -> 3DS/R36S.
24 poses so2_* na imagem de slot livre variante/meio, sem tocar
slot t_* (trava manifesto triplo), sem token/clip/tick/caixa
novo. Sombra so tinha leva t_*: livres var/meio; usados
14 var + 10 meio no 3DS. R36S sombra 187 PNG, ch=11.
Transformacao inicio/meio entram em slot variante (entrada/
especial). Ressalvas declaradas por pose. Sem aprovacao
Guigo, 60%/40%, sem subir.
Uso: gerar_triplo2_sombra_paridade_2026_12_26.py triplo2-3ds|triplo2-r36s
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
               / "sprites/sombra/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo2-sombra-2026-12-26/backups")

POSES = ("vitoria_garra_alta esquiva_manto cair_costas "
         "max_trevas_carga levantar_meio rolamento_saida "
         "taunt_chamando derrota_joelhos transformacao_inicio "
         "andar_passada correr_manto apanhar_aereo_girando "
         "rec_aerea_manto apanhar_barriga bloquear_cruzado "
         "bloquear_agachado_manto pular_descida_garra "
         "impacto_guarda_agachado agachar_manto pouso_meio "
         "impacto_guarda_aberto virar_manto transformacao_meio "
         "tonto_cambaleio").split()

SLOT_3DS = {
    "vitoria_garra_alta": ("sombra_var00", "vitoria_b", ""),
    "esquiva_manto": ("meio_sombra_00", "esquiva_b", ""),
    "cair_costas": ("sombra_var02", "cair_b", ""),
    "max_trevas_carga": ("sombra_var03", "especial_b", "max em especial variante"),
    "levantar_meio": ("meio_sombra_01", "levantar_b", ""),
    "rolamento_saida": ("meio_sombra_04", "esquiva_c", "saida rolamento em esquiva variante"),
    "taunt_chamando": ("sombra_var05", "taunt_b", "garra semicerrada chamando"),
    "derrota_joelhos": ("meio_sombra_05", "cair_c", "joelhos em cair variante"),
    "transformacao_inicio": ("sombra_var06", "entrada_b", "transformacao em entrada variante"),
    "andar_passada": ("meio_sombra_06", "andar_b", ""),
    "correr_manto": ("sombra_var07", "correr_b", ""),
    "apanhar_aereo_girando": ("sombra_var08", "hit_b", "apanhar aereo em hit variante"),
    "rec_aerea_manto": ("meio_sombra_09", "pular_b", ""),
    "apanhar_barriga": ("sombra_var09", "hit_c", ""),
    "bloquear_cruzado": ("sombra_var10", "bloquear_b", ""),
    "bloquear_agachado_manto": ("meio_sombra_10", "agachar_b", "guarda em X vizinha"),
    "pular_descida_garra": ("sombra_var11", "pular_c", ""),
    "impacto_guarda_agachado": ("meio_sombra_11", "agachar_c", "guarda em X vizinha"),
    "agachar_manto": ("sombra_var16", "agachar_d", ""),
    "pouso_meio": ("meio_sombra_12", "pular_d", "pouso em pular variante"),
    "impacto_guarda_aberto": ("sombra_var17", "bloquear_c", "garras abertas sem cruzar"),
    "virar_manto": ("meio_sombra_13", "virar_b", "costas parciais"),
    "transformacao_meio": ("sombra_var18", "especial_c", "transformacao em especial variante"),
    "tonto_cambaleio": ("meio_sombra_14", "tonto_b", ""),
}
SLOT_R36S = {
    "vitoria_garra_alta": ("vitoria_b", ""),
    "esquiva_manto": ("esquiva_b", ""),
    "cair_costas": ("cair_b", ""),
    "max_trevas_carga": ("especial_b", "max em especial variante"),
    "levantar_meio": ("levantar_b", ""),
    "rolamento_saida": ("esquiva3_c", "saida rolamento em esquiva variante"),
    "taunt_chamando": ("taunt_b", "garra semicerrada chamando"),
    "derrota_joelhos": ("cair25_c", "joelhos em cair variante"),
    "transformacao_inicio": ("dash_b", "transformacao em dash variante"),
    "andar_passada": ("andar_b", ""),
    "correr_manto": ("correr_b", ""),
    "apanhar_aereo_girando": ("hit_b", "apanhar aereo em hit variante"),
    "rec_aerea_manto": ("pular_b", ""),
    "apanhar_barriga": ("hit2_b", ""),
    "bloquear_cruzado": ("bloquear_b", ""),
    "bloquear_agachado_manto": ("agachar25_b", "guarda em X vizinha"),
    "pular_descida_garra": ("pular2_c", ""),
    "impacto_guarda_agachado": ("agachar25_c", "guarda em X vizinha"),
    "agachar_manto": ("agachar_c", ""),
    "pouso_meio": ("pular2_b", "pouso em pular variante"),
    "impacto_guarda_aberto": ("bloquear_c", "garras abertas sem cruzar"),
    "virar_manto": ("virar_b", "costas parciais"),
    "transformacao_meio": ("especial_c", "transformacao em especial variante"),
    "tonto_cambaleio": ("tonto_b", ""),
}


def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
    """alvos: [(pose, Path destino, rotulo, ressalva)]."""
    feitos = 0
    pasta_backup.mkdir(parents=True, exist_ok=True)
    for pose, destino, rotulo, ressalva in alvos:
        chave = f"sombra/{rotulo}"
        atual = hashlib.md5(destino.read_bytes()).hexdigest()
        antes_reg = anteriores.get(chave)
        if antes_reg and antes_reg.get("depois") == atual:
            registros[chave] = antes_reg
            continue
        copia = pasta_backup / destino.name
        if not copia.exists():
            copia.write_bytes(destino.read_bytes())
        fonte = Image.open(MOBILE_PIU
                           / f"so2_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"so2_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.269.0 so2_* Sombra (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo2-sombra-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot n2 pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("sombra/")}
    alvos = []
    for pose in POSES:
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) == 24
    idle = Image.open(gfx / "meio_sombra_00.png").convert("RGBA")  # esquiva_b (referencia de fracao)
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo2 3ds sombra: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"sombra/{SLOT_3DS[pose][0]}"]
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
    manifesto = base / "tools/triplo2-sombra-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("sombra/")}
    destino_dir = base / "gamedata/sprites/sombra/skin1"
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
        reg = registros[f"sombra/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((11, pose_idx), 1000))  # ch=11 sombra
        reg["permille_base"] = base_perm
        reg["ch"] = 11
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo2 r36s sombra: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"sombra/{SLOT_R36S[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"],
              reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"],
              "permille", reg["permille_base"], "->",
              reg["permille"])
    if feitos:
        partes = sorted((base / "tools").glob(
            "sprites-sombra-parte*.zip"))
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
                    z.write(p, f"gamedata/sprites/sombra/skin1/"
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
        sys.exit("uso: gerar_triplo2_sombra_paridade_2026_12_26.py "
                 "triplo2-3ds|triplo2-r36s")
