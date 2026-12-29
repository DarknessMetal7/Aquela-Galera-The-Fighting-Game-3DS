#!/usr/bin/env python3
"""Triplo 2 do Batuta (x_*, Mobile 0.257.0) -> 3DS/R36S.

Molde: gerar_triplo2_paridade_2026_12_26.py (leva Darkness x_*):
as 24 poses x_* do Batuta entram na IMAGEM de um slot variante/meio
LIVRE da mesma familia semantica (sem tocar slot ja ocupado pelas
t_* de 2026-12-25), sem token/clip/tick/caixa/dano/save novo.
Escala pela fracao de conteudo do canvas, pes na base do slot;
pose larga alarga o canvas ate 2,2x sem deformar (R36S: permille
LARG_POSE_LARGA ch=1 multiplicado pelo mesmo fator, emitido no
manifesto + tabela mesclada pra colar no main.c). So o Batuta;
Jhonatan fora. Folha gerada da referencia aprovada: nao e desenho
a mao nem igual ao video, nao declara pronto (60%/faltam 40%),
local sem subir. Ressalvas das folhas: empurrao ombro/cotovelo,
chute quase extensao, vitoria sem tatuagem no braco erguido,
esfera/brilho da onda mantidos.
Manifesto: tools/triplo2-batuta-paridade-2026-12-26.json em cada
repo; reaplicar sem regenerar nao mexe (hash confere).
Uso: gerar_triplo2_batuta_paridade_2026_12_26.py triplo2-3ds|triplo2-r36s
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
MOBILE_RODOLPHO = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets"
                / "sprites/rodolpho/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo2-batuta-2026-12-26/backups")

POSES = ("andartras_passagem andartras_calcanhar tonto_esquerda "
         "tonto_direita tonto_cabeca_baixa soco_baixo_ativo "
         "agarrao_fechando empurrao_ombro onda_carga onda_disparo "
         "sismico_carga chute_pesado_meio virar_meio virar_costas "
         "derrota_chao derrota_joelhos entrada_chegada "
         "vitoria_final correr_passagem correr_contato "
         "esquiva_mergulho rolamento_inicio rolamento_fim "
         "recuo_guarda_passo").split()

# pose x_* -> (arquivo slot 3DS, semantica do slot, ressalva)
# batuta: var 54 (19 t_*), meio 28 (5 t_*); livres 35 var + 23 meio
SLOT_3DS = {
    "andartras_passagem": ("meio_batuta_09", "andar3_b",
                           "sem slot andartras livre; passo de "
                           "andar variante"),
    "andartras_calcanhar": ("meio_batuta_20", "andar2_c",
                            "sem slot andartras livre; passo de "
                            "andar variante"),
    "tonto_esquerda": ("batuta_var26", "tonto_b", ""),
    "tonto_direita": ("batuta_var06", "hit_b",
                      "so um slot tonto livre; hit variante"),
    "tonto_cabeca_baixa": ("batuta_var28", "hit2_b",
                           "so um slot tonto livre; hit variante"),
    "soco_baixo_ativo": ("batuta_var12", "agachar_b",
                         "slots soco ocupados pelas t_*; agachado "
                         "do soco baixo"),
    "agarrao_fechando": ("batuta_var40", "dedicada_b",
                         "sem slot agarrao; assinatura variante"),
    "empurrao_ombro": ("batuta_var39", "dedicada_prep_b",
                       "ombrada prep variante; folha le "
                       "ombro/cotovelo"),
    "onda_carga": ("batuta_var19", "especial_c", ""),
    "onda_disparo": ("batuta_var41", "especial_b", ""),
    "sismico_carga": ("batuta_var11", "idle15",
                      "especial ocupados pelas t_*/onda; carga "
                      "em pe"),
    "chute_pesado_meio": ("batuta_var29", "chute_b",
                          "folha quase em extensao total"),
    "virar_meio": ("batuta_var25", "andar2_b",
                   "sem slot virar livre; passo de andar"),
    "virar_costas": ("batuta_var32", "andar_c",
                     "sem slot virar livre; passo de andar"),
    "derrota_chao": ("batuta_var00", "cair_b", ""),
    "derrota_joelhos": ("batuta_var49", "cair_e",
                        "cauda do cair/derrota"),
    "entrada_chegada": ("batuta_var27", "andar_b", ""),
    "vitoria_final": ("meio_batuta_06", "vitoria_b",
                      "braco erguido sem tatuagem visivel"),
    "correr_passagem": ("meio_batuta_15", "correr_b", ""),
    "correr_contato": ("meio_batuta_26", "correr15", ""),
    "esquiva_mergulho": ("meio_batuta_12", "agachar_b",
                         "esquiva baixa/mergulho meio"),
    "rolamento_inicio": ("batuta_var02", "cair2_b",
                         "rolamento meio ocupado pela "
                         "t_rolamento_meio"),
    "rolamento_fim": ("batuta_var09", "levantar_b", ""),
    "recuo_guarda_passo": ("meio_batuta_24", "bloquear_c",
                           "bloquear_b ocupado pela "
                           "t_defender_impacto"),
}
# pose x_* -> (slot R36S, ressalva); derivados _b/_c livres
SLOT_R36S = {
    "andartras_passagem": ("andar_b",
                           "sem slot andartras; passo de andar "
                           "(andar15/25_b das t_*)"),
    "andartras_calcanhar": ("andar2_b",
                            "sem slot andartras; passo de andar"),
    "tonto_esquerda": ("tonto_b", ""),
    "tonto_direita": ("tonto_c", ""),
    "tonto_cabeca_baixa": ("tonto2_b", ""),
    "soco_baixo_ativo": ("soco2_b",
                         "soco_b/c/15/25 das t_*; soco variante"),
    "agarrao_fechando": ("especial2_c",
                         "sem slot agarrao; especial variante"),
    "empurrao_ombro": ("especial15_c",
                       "ombrada prep variante (especial15_b da "
                       "t_ombrada_prep); folha ombro/cotovelo"),
    "onda_carga": ("especial_c", ""),
    "onda_disparo": ("especial2_b", ""),
    "sismico_carga": ("soco25_c",
                      "especial ocupados pelas t_*/onda/agarrao/"
                      "empurrao; soco variante"),
    "chute_pesado_meio": ("chute_b",
                          "folha quase em extensao total"),
    "virar_meio": ("virar_b", ""),
    "virar_costas": ("virar2_b", ""),
    "derrota_chao": ("cair_b", ""),
    "derrota_joelhos": ("cair_c", "cauda do cair/derrota"),
    "entrada_chegada": ("andar3_b", "passo de chegada"),
    "vitoria_final": ("vitoria_b",
                      "braco erguido sem tatuagem visivel"),
    "correr_passagem": ("correr_b", ""),
    "correr_contato": ("correr_c",
                       "correr15_b ocupado pela t_correr_aereo"),
    "esquiva_mergulho": ("esquiva2_b",
                         "esquiva2_c ocupado pela "
                         "t_rolamento_meio"),
    "rolamento_inicio": ("esquiva_b",
                         "rolamento meio ocupado pela "
                         "t_rolamento_meio"),
    "rolamento_fim": ("levantar_b",
                      "levantar15_b ocupado pela "
                      "t_levantar_ajoelhado"),
    "recuo_guarda_passo": ("bloquear_b",
                           "bloquear15_b ocupado pela "
                           "t_defender_impacto"),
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
                           / f"x_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"x_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.257.0 x_* Batuta (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo2-batuta-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    man_t = base / "tools/triplo-paridade-2026-12-25.json"
    if man_t.exists():
        t_ocupados = {k.split("/", 1)[1] for k in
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
    print(f"triplo2 3ds batuta: 24 poses mapeadas, "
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
    manifesto = base / "tools/triplo2-batuta-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    man_t = base / "tools/triplo-paridade-2026-12-25.json"
    if man_t.exists():
        t_ocupados = {k.split("/", 1)[1] for k in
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
    print(f"triplo2 r36s rodolpho: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo2-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo2-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo2_paridade_2026_12_26.py "
                 "triplo2-3ds|triplo2-r36s")
