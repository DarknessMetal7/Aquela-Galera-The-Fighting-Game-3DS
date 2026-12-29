"""Triplo2 do PV Pvoi (pv3_*, Mobile 0.273.0) -> 3DS/R36S.
24 poses pv3_* na imagem de slot livre variante/meio, sem tocar
slot t_* (trava manifesto triplo), sem token/clip/tick/caixa
novo. PV so tinha leva t_*: livres var/meio; usados
12 var + 12 meio no 3DS. R36S paulo-vitor-pv 187 PNG, ch=10.
Ressalvas declaradas por pose. Sem aprovacao Guigo, 60%/40%,
sem subir.
Uso: gerar_triplo2_pv_paridade_2026_12_26.py triplo2-3ds|triplo2-r36s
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
               / "sprites/pv/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo2-pv-2026-12-26/backups")

POSES = ("vitoria_quique cair_joelho rolamento_giro max_quique entrada_corrente taunt_chama esquiva_abaixa tonto_quique derrota_joelhos unico_chute_giro super_tornado_prep recuo_quique frente_cotovelo forte_chute_alto especial_tornado levantar_quique andar_tras_quique rec_aerea_giro empurrao_palmas correr_passada rasteira_varrida chute_recupera chute_aereo_giro andar_quique").split()

SLOT_3DS = {
    "vitoria_quique": ("pv_var00", "vitoria_b", ""),
    "cair_joelho": ("meio_pv_00", "cair_b", ""),
    "rolamento_giro": ("meio_pv_04", "esquiva3_b", "rolamento em esquiva variante"),
    "max_quique": ("meio_pv_01", "especial_b", "max em especial variante"),
    "entrada_corrente": ("pv_var02", "dash_b", "entrada em dash variante"),
    "taunt_chama": ("pv_var03", "taunt_b", ""),
    "esquiva_abaixa": ("pv_var05", "esquiva_b", ""),
    "tonto_quique": ("meio_pv_05", "tonto_b", ""),
    "derrota_joelhos": ("pv_var06", "cair25_b", "joelhos em cair variante"),
    "unico_chute_giro": ("meio_pv_10", "chute2_b", "unico de costas parciais"),
    "super_tornado_prep": ("pv_var10", "especial_c", "super em especial variante"),
    "recuo_quique": ("meio_pv_11", "bloquear_b", "recuo em bloquear variante"),
    "frente_cotovelo": ("pv_var09", "especial15_c", "frente em especial variante"),
    "forte_chute_alto": ("pv_var08", "soco25_c", "forte em soco variante"),
    "especial_tornado": ("meio_pv_09", "especial2_c", ""),
    "levantar_quique": ("pv_var11", "levantar_b", ""),
    "andar_tras_quique": ("meio_pv_06", "andar2_b", "andar tras em andar variante"),
    "rec_aerea_giro": ("pv_var07", "pular_b", ""),
    "empurrao_palmas": ("meio_pv_13", "bloquear2_c", "empurrao em bloquear variante"),
    "correr_passada": ("meio_pv_12", "correr_b", ""),
    "rasteira_varrida": ("meio_pv_15", "agachar25_c", "rasteira em agachar variante"),
    "chute_recupera": ("pv_var17", "chute3_b", "le joelho levantado"),
    "chute_aereo_giro": ("meio_pv_16", "chute15_c", "chute aereo em chute variante"),
    "andar_quique": ("pv_var16", "andar_b", "andar em variante"),
}
SLOT_R36S = {
    "vitoria_quique": ("vitoria_b", ""),
    "cair_joelho": ("cair_b", ""),
    "rolamento_giro": ("esquiva3_b", "rolamento em esquiva variante"),
    "max_quique": ("especial_b", "max em especial variante"),
    "entrada_corrente": ("dash_b", "entrada em dash variante"),
    "taunt_chama": ("taunt_b", ""),
    "esquiva_abaixa": ("esquiva_b", ""),
    "tonto_quique": ("tonto_b", ""),
    "derrota_joelhos": ("cair25_b", "joelhos em cair variante"),
    "unico_chute_giro": ("chute2_b", "unico de costas parciais"),
    "super_tornado_prep": ("especial_c", "super em especial variante"),
    "recuo_quique": ("bloquear_b", "recuo em bloquear variante"),
    "frente_cotovelo": ("especial15_c", "frente em especial variante"),
    "forte_chute_alto": ("soco25_c", "forte em soco variante"),
    "especial_tornado": ("especial2_c", ""),
    "levantar_quique": ("levantar_b", ""),
    "andar_tras_quique": ("andar2_b", "andar tras em andar variante"),
    "rec_aerea_giro": ("pular_b", ""),
    "empurrao_palmas": ("bloquear2_c", "empurrao em bloquear variante"),
    "correr_passada": ("correr_b", ""),
    "rasteira_varrida": ("agachar25_c", "rasteira em agachar variante"),
    "chute_recupera": ("chute3_b", "le joelho levantado"),
    "chute_aereo_giro": ("chute15_c", "chute aereo em chute variante"),
    "andar_quique": ("andar_b", "andar em variante"),
}


def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
    """alvos: [(pose, Path destino, rotulo, ressalva)]."""
    feitos = 0
    pasta_backup.mkdir(parents=True, exist_ok=True)
    for pose, destino, rotulo, ressalva in alvos:
        chave = f"pv/{rotulo}"
        atual = hashlib.md5(destino.read_bytes()).hexdigest()
        antes_reg = anteriores.get(chave)
        if antes_reg and antes_reg.get("depois") == atual:
            registros[chave] = antes_reg
            continue
        copia = pasta_backup / destino.name
        if not copia.exists():
            copia.write_bytes(destino.read_bytes())
        fonte = Image.open(MOBILE_PIU
                           / f"pv3_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"pv3_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.273.0 pv3_* Jao (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo2-pv-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot n2 pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("pv/")}
    alvos = []
    for pose in POSES:
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) == 24
    # fracao de conteudo do molde t_ (0,80, igual leva Rafael)
    frac_ref = 0.80
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo2 3ds pv: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"pv/{SLOT_3DS[pose][0]}"]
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
    manifesto = base / "tools/triplo2-pv-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("pv/")}
    destino_dir = base / "gamedata/sprites/paulo-vitor-pv/skin1"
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
        reg = registros[f"pv/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((10, pose_idx), 1000))  # ch=10 pv
        reg["permille_base"] = base_perm
        reg["ch"] = 10
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo2 r36s pv: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"pv/{SLOT_R36S[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"],
              reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"],
              "permille", reg["permille_base"], "->",
              reg["permille"])
    if feitos:
        partes = sorted((base / "tools").glob(
            "sprites-paulo-vitor-pv-parte*.zip"))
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
                    z.write(p, f"gamedata/sprites/paulo-vitor-pv/skin1/"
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
        sys.exit("uso: gerar_triplo2_pv_paridade_2026_12_26.py "
                 "triplo2-3ds|triplo2-r36s")
