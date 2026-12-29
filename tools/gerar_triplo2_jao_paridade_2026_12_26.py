"""Triplo2 do Jao Sequela (ja2_*, Mobile 0.272.0) -> 3DS/R36S.
24 poses ja2_* na imagem de slot livre variante/meio, sem tocar
slot t_* (trava manifesto triplo), sem token/clip/tick/caixa
novo. Jao so tinha leva t_*: livres var/meio; usados
12 var + 12 meio no 3DS. R36S joao-sequela 187 PNG, ch=6.
Ressalvas declaradas por pose. Sem aprovacao Guigo, 60%/40%,
sem subir.
Uso: gerar_triplo2_jao_paridade_2026_12_26.py triplo2-3ds|triplo2-r36s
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
               / "sprites/joao/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo2-jao-2026-12-26/backups")

POSES = ("vitoria_punho cair_costas entrada_passo max_carga taunt_chama rolamento_meio esquiva_passo tonto_cambaleio derrota_joelhos andar_tras_passada rec_aerea_giro especial_arco forte_soco unico_chute frente_palma recuo_guarda super_carga correr_passada levantar_apoio empurrao_palmas apanhar_aereo_recua chute_recupera rasteira_varrida chute_aereo_extende").split()

SLOT_3DS = {
    "vitoria_punho": ("joao_var00", "vitoria_b", ""),
    "cair_costas": ("meio_joao_00", "cair_b", ""),
    "entrada_passo": ("joao_var02", "dash_b", "entrada em dash variante"),
    "max_carga": ("meio_joao_01", "especial_b", "max em especial variante"),
    "taunt_chama": ("joao_var03", "taunt_b", "aponta mais que chama"),
    "rolamento_meio": ("meio_joao_04", "esquiva3_b", "enrolado de costas no meio"),
    "esquiva_passo": ("joao_var05", "esquiva_b", ""),
    "tonto_cambaleio": ("meio_joao_05", "tonto_b", "espirais de tontura no quadro"),
    "derrota_joelhos": ("joao_var06", "cair25_b", "joelhos em cair variante"),
    "andar_tras_passada": ("meio_joao_06", "andar2_b", ""),
    "rec_aerea_giro": ("joao_var07", "pular_b", ""),
    "especial_arco": ("meio_joao_09", "especial2_c", "palma vizinha frente"),
    "forte_soco": ("joao_var08", "soco25_c", ""),
    "unico_chute": ("meio_joao_10", "chute2_b", ""),
    "frente_palma": ("joao_var09", "especial15_c", "palma vizinha especial"),
    "recuo_guarda": ("meio_joao_11", "bloquear_b", ""),
    "super_carga": ("joao_var10", "especial_c", ""),
    "correr_passada": ("meio_joao_12", "correr_b", ""),
    "levantar_apoio": ("joao_var11", "levantar_b", ""),
    "empurrao_palmas": ("meio_joao_13", "bloquear2_c", ""),
    "apanhar_aereo_recua": ("joao_var16", "hit2_c", "apanhar aereo em hit variante"),
    "chute_recupera": ("joao_var17", "chute3_b", "le joelho levantado recolhendo"),
    "rasteira_varrida": ("meio_joao_15", "agachar25_c", "rasteira em agachar variante"),
    "chute_aereo_extende": ("meio_joao_16", "chute15_c", "chute aereo em chute variante"),
}
SLOT_R36S = {
    "vitoria_punho": ("vitoria_b", ""),
    "cair_costas": ("cair_b", ""),
    "entrada_passo": ("dash_b", "entrada em dash variante"),
    "max_carga": ("especial_b", "max em especial variante"),
    "taunt_chama": ("taunt_b", "aponta mais que chama"),
    "rolamento_meio": ("esquiva3_b", "enrolado de costas no meio"),
    "esquiva_passo": ("esquiva_b", ""),
    "tonto_cambaleio": ("tonto_b", "espirais de tontura no quadro"),
    "derrota_joelhos": ("cair25_b", "joelhos em cair variante"),
    "andar_tras_passada": ("andar2_b", ""),
    "rec_aerea_giro": ("pular_b", ""),
    "especial_arco": ("especial2_c", "palma vizinha frente"),
    "forte_soco": ("soco25_c", ""),
    "unico_chute": ("chute2_b", ""),
    "frente_palma": ("especial15_c", "palma vizinha especial"),
    "recuo_guarda": ("bloquear_b", ""),
    "super_carga": ("especial_c", ""),
    "correr_passada": ("correr_b", ""),
    "levantar_apoio": ("levantar_b", ""),
    "empurrao_palmas": ("bloquear2_c", ""),
    "apanhar_aereo_recua": ("hit2_c", "apanhar aereo em hit variante"),
    "chute_recupera": ("chute3_b", "le joelho levantado recolhendo"),
    "rasteira_varrida": ("agachar25_c", "rasteira em agachar variante"),
    "chute_aereo_extende": ("chute15_c", "chute aereo em chute variante"),
}


def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
    """alvos: [(pose, Path destino, rotulo, ressalva)]."""
    feitos = 0
    pasta_backup.mkdir(parents=True, exist_ok=True)
    for pose, destino, rotulo, ressalva in alvos:
        chave = f"joao/{rotulo}"
        atual = hashlib.md5(destino.read_bytes()).hexdigest()
        antes_reg = anteriores.get(chave)
        if antes_reg and antes_reg.get("depois") == atual:
            registros[chave] = antes_reg
            continue
        copia = pasta_backup / destino.name
        if not copia.exists():
            copia.write_bytes(destino.read_bytes())
        fonte = Image.open(MOBILE_PIU
                           / f"ja2_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"ja2_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.272.0 ja2_* Jao (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo2-jao-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot n2 pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("joao/")}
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
    print(f"triplo2 3ds jao: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"joao/{SLOT_3DS[pose][0]}"]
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
    manifesto = base / "tools/triplo2-jao-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("joao/")}
    destino_dir = base / "gamedata/sprites/joao-sequela/skin1"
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
        reg = registros[f"joao/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((6, pose_idx), 1000))  # ch=6 jao
        reg["permille_base"] = base_perm
        reg["ch"] = 6
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo2 r36s jao: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"joao/{SLOT_R36S[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"],
              reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"],
              "permille", reg["permille_base"], "->",
              reg["permille"])
    if feitos:
        partes = sorted((base / "tools").glob(
            "sprites-joao-sequela-parte*.zip"))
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
                    z.write(p, f"gamedata/sprites/joao-sequela/skin1/"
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
        sys.exit("uso: gerar_triplo2_jao_paridade_2026_12_26.py "
                 "triplo2-3ds|triplo2-r36s")
