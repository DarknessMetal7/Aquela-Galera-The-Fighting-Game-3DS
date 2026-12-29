"""Triplo2 do Rafael (rf2_*, Mobile 0.270.0) -> 3DS/R36S.
24 poses rf2_* na imagem de slot livre variante/meio, sem tocar
slot t_* (trava manifesto triplo), sem token/clip/tick/caixa
novo. Rafael so tinha leva t_*: livres var/meio; usados
12 var + 12 meio no 3DS. R36S rafael-nazario 187 PNG, ch=8.
Ressalvas declaradas por pose. Sem aprovacao Guigo, 60%/40%,
sem subir.
Uso: gerar_triplo2_rafael_paridade_2026_12_26.py triplo2-3ds|triplo2-r36s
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
               / "sprites/rafael/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo2-rafael-2026-12-26/backups")

POSES = ("vitoria_cambaleio esquiva_tombo cair_sentado "
         "rolamento_meio max_carga entrada_tropeco "
         "taunt_riso tonto_giro derrota_joelhos "
         "andar_tras_passada unico_chute_giro super_carga "
         "recuo_guarda frente_palma forte_palma "
         "especial_giro correr_tropeco rec_aerea_giro "
         "levantar_apoio empurrao_ombro andar_passada "
         "rasteira_varrida pular_subida chute_recupera").split()

SLOT_3DS = {
    "vitoria_cambaleio": ("rafael_var00", "vitoria_b", ""),
    "esquiva_tombo": ("meio_rafael_00", "esquiva_b", ""),
    "cair_sentado": ("rafael_var02", "cair_b", "cair sentado no ar"),
    "rolamento_meio": ("meio_rafael_01", "esquiva3_b", "cabeca no chao no giro"),
    "max_carga": ("rafael_var03", "especial_b", "max em especial variante"),
    "entrada_tropeco": ("meio_rafael_04", "dash_b", "entrada em dash variante"),
    "taunt_riso": ("rafael_var05", "taunt_b", ""),
    "tonto_giro": ("meio_rafael_05", "tonto_b", "olhos em espiral"),
    "derrota_joelhos": ("rafael_var06", "cair25_b", "joelhos em cair variante"),
    "andar_tras_passada": ("meio_rafael_06", "andar2_b", ""),
    "unico_chute_giro": ("rafael_var07", "chute2_b", ""),
    "super_carga": ("meio_rafael_09", "especial_c", "aura rosada do despill"),
    "recuo_guarda": ("rafael_var08", "bloquear_b", ""),
    "frente_palma": ("meio_rafael_10", "especial15_c", "palma vizinha da forte"),
    "forte_palma": ("rafael_var09", "soco25_c", "palma vizinha da frente"),
    "especial_giro": ("meio_rafael_11", "especial2_c", "arco grande"),
    "correr_tropeco": ("rafael_var10", "correr_b", ""),
    "rec_aerea_giro": ("meio_rafael_12", "pular_b", ""),
    "levantar_apoio": ("rafael_var11", "levantar_b", ""),
    "empurrao_ombro": ("meio_rafael_13", "bloquear2_c", "palmas fundidas"),
    "andar_passada": ("rafael_var16", "andar_b", ""),
    "rasteira_varrida": ("meio_rafael_14", "agachar_c", "rasteira em agachar variante"),
    "pular_subida": ("rafael_var17", "pular2_b", ""),
    "chute_recupera": ("meio_rafael_15", "chute3_b", "le extensao total"),
}
SLOT_R36S = {
    "vitoria_cambaleio": ("vitoria_b", ""),
    "esquiva_tombo": ("esquiva_b", ""),
    "cair_sentado": ("cair_b", "cair sentado no ar"),
    "rolamento_meio": ("esquiva3_b", "cabeca no chao no giro"),
    "max_carga": ("especial_b", "max em especial variante"),
    "entrada_tropeco": ("dash_b", "entrada em dash variante"),
    "taunt_riso": ("taunt_b", ""),
    "tonto_giro": ("tonto_b", "olhos em espiral"),
    "derrota_joelhos": ("cair25_b", "joelhos em cair variante"),
    "andar_tras_passada": ("andar2_b", ""),
    "unico_chute_giro": ("chute2_b", ""),
    "super_carga": ("especial_c", "aura rosada do despill"),
    "recuo_guarda": ("bloquear_b", ""),
    "frente_palma": ("especial15_c", "palma vizinha da forte"),
    "forte_palma": ("soco25_c", "palma vizinha da frente"),
    "especial_giro": ("especial2_c", "arco grande"),
    "correr_tropeco": ("correr_b", ""),
    "rec_aerea_giro": ("pular_b", ""),
    "levantar_apoio": ("levantar_b", ""),
    "empurrao_ombro": ("bloquear2_c", "palmas fundidas"),
    "andar_passada": ("andar_b", ""),
    "rasteira_varrida": ("agachar_c", "rasteira em agachar variante"),
    "pular_subida": ("pular2_b", ""),
    "chute_recupera": ("chute3_b", "le extensao total"),
}


def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
    """alvos: [(pose, Path destino, rotulo, ressalva)]."""
    feitos = 0
    pasta_backup.mkdir(parents=True, exist_ok=True)
    for pose, destino, rotulo, ressalva in alvos:
        chave = f"rafael/{rotulo}"
        atual = hashlib.md5(destino.read_bytes()).hexdigest()
        antes_reg = anteriores.get(chave)
        if antes_reg and antes_reg.get("depois") == atual:
            registros[chave] = antes_reg
            continue
        copia = pasta_backup / destino.name
        if not copia.exists():
            copia.write_bytes(destino.read_bytes())
        fonte = Image.open(MOBILE_PIU
                           / f"rf2_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"rf2_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.270.0 rf2_* Rafael (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo2-rafael-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot n2 pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("rafael/")}
    alvos = []
    for pose in POSES:
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) == 24
    # fracao de conteudo do molde t_ do Rafael (var 76/97=0,78;
    # meio antigo esquiva 46/74=0,62 encolheria a pose nova)
    frac_ref = 0.80
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo2 3ds rafael: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"rafael/{SLOT_3DS[pose][0]}"]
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
    manifesto = base / "tools/triplo2-rafael-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("rafael/")}
    destino_dir = base / "gamedata/sprites/rafael-nazario/skin1"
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
        reg = registros[f"rafael/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((8, pose_idx), 1000))  # ch=8 rafael
        reg["permille_base"] = base_perm
        reg["ch"] = 8
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo2 r36s rafael: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"rafael/{SLOT_R36S[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"],
              reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"],
              "permille", reg["permille_base"], "->",
              reg["permille"])
    if feitos:
        partes = sorted((base / "tools").glob(
            "sprites-rafael-nazario-parte*.zip"))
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
                    z.write(p, f"gamedata/sprites/rafael-nazario/skin1/"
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
        sys.exit("uso: gerar_triplo2_rafael_paridade_2026_12_26.py "
                 "triplo2-3ds|triplo2-r36s")
