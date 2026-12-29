#!/usr/bin/env python3
"""Triplo 3 do Darkness (y_*, Mobile 0.258.0) -> 3DS/R36S.

Molde: gerar_triplo2_batuta_paridade_2026_12_26.py: as 24 poses
y_* do Darkness entram na IMAGEM de um slot variante/meio LIVRE
da mesma familia semantica (sem tocar slot das 264 t_* nem das
x_* anteriores), sem token/clip/tick/caixa/dano/save novo.
3DS Darkness livres antes: 19 var + 22 meio (semantica VAR/MEIO
de gerar_paridade_video_2026_12_25.py); usados 11 var + 13 meio,
restam 8 var + 9 meio. R36S guigo segue 187 PNG.
Escala pela fracao de conteudo do canvas, pes na base do slot;
pose larga alarga o canvas ate 2,2x sem deformar (R36S: permille
LARG_POSE_LARGA ch=0 multiplicado pelo mesmo fator, emitido no
manifesto + tabela mesclada pra colar no main.c). So o Darkness;
Jhonatan fora. Ressalvas das folhas: andar tras so le no
movimento; rekka3 fim do rasgo; correr_contato pe sem contato
claro; taunt sorriso marcado. Folha gerada da referencia
aprovada: nao e desenho a mao nem igual ao video (60%/40%),
local sem subir.
Manifesto: tools/triplo3-darkness-paridade-2026-12-26.json em
cada repo; reaplicar sem regenerar nao mexe (hash confere).
Uso: gerar_triplo3_darkness_paridade_2026_12_26.py triplo3-3ds|triplo3-r36s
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
           / "triplo3-darkness-2026-12-26/backups")

POSES = ("tonto_esquerda tonto_direita tonto_cabeca_baixa "
         "andartras_passagem andartras_calcanhar virar_costas "
         "rolamento_inicio rolamento_fim derrota_joelhos "
         "rekka2_cruzado rekka3_descendente garra_aerea_mergulho "
         "entrada_chegada vitoria_final defender_agachado_impacto "
         "correr_passagem correr_contato esquiva_mergulho "
         "garra_baixa_varrida dash_inicio backdash_pouso "
         "pular_subida pouso_agachado taunt_garra_baixa").split()

# pose y_* -> (arquivo slot 3DS, semantica do slot, ressalva)
# darkness: var 61 (21 t_* + 21 x_*), meio 28 (3 t_* + 3 x_*)
SLOT_3DS = {
    "tonto_esquerda": ("meio_darkness_03", "tonto2", ""),
    "tonto_direita": ("meio_darkness_04", "hit_b",
                      "so um slot tonto livre; hit variante"),
    "tonto_cabeca_baixa": ("meio_darkness_16", "hit_c",
                           "so um slot tonto livre; hit variante"),
    "andartras_passagem": ("meio_darkness_08", "andar2_b",
                           "sem slot andartras livre; passo de "
                           "andar variante; direcao so no "
                           "movimento"),
    "andartras_calcanhar": ("meio_darkness_09", "andar3_b",
                            "sem slot andartras livre; passo de "
                            "andar variante; direcao so no "
                            "movimento"),
    "virar_costas": ("darkness_var34", "andar2_c",
                     "sem slot virar livre; passo de andar"),
    "rolamento_inicio": ("darkness_var02", "cair2_b",
                         "rolamento sem slot proprio livre"),
    "rolamento_fim": ("meio_darkness_25", "levantar_c", ""),
    "derrota_joelhos": ("darkness_var45", "cair_d",
                        "cauda do cair/derrota"),
    "rekka2_cruzado": ("darkness_var50", "soco15",
                       "garra variante"),
    "rekka3_descendente": ("darkness_var39", "dedicada_prep_b",
                           "assinatura prep variante; folha le "
                           "fim do rasgo"),
    "garra_aerea_mergulho": ("darkness_var08", "pular_b",
                             "mergulho aereo em pular variante"),
    "entrada_chegada": ("meio_darkness_20", "andar2_c",
                        "passo de chegada"),
    "vitoria_final": ("meio_darkness_18", "vitoria_c", ""),
    "defender_agachado_impacto": ("meio_darkness_24",
                                  "bloquear_c",
                                  "bloquear variante"),
    "correr_passagem": ("meio_darkness_26", "correr15", ""),
    "correr_contato": ("meio_darkness_27", "correr25",
                       "pe sem contato claro na folha"),
    "esquiva_mergulho": ("darkness_var07", "cair_c",
                         "mergulho baixo em cair variante"),
    "garra_baixa_varrida": ("meio_darkness_23", "agachar_c",
                            "varrida agachada variante"),
    "dash_inicio": ("darkness_var48", "correr_d",
                    "dash meio ocupado pelas t_*/x_*; correr "
                    "variante"),
    "backdash_pouso": ("darkness_var04", "pular15",
                       "pouso pra tras em pular variante"),
    "pular_subida": ("darkness_var05", "pular2_b", ""),
    "pouso_agachado": ("meio_darkness_14", "cair_c",
                       "pouso fundo em cair variante"),
    "taunt_garra_baixa": ("darkness_var38", "taunt_b",
                          "sorriso marcado na folha"),
}
# pose y_* -> (slot R36S, ressalva); variantes _b/_c/_d livres
SLOT_R36S = {
    "tonto_esquerda": ("tonto_c", ""),
    "tonto_direita": ("tonto2_b", ""),
    "tonto_cabeca_baixa": ("tonto2_c", ""),
    "andartras_passagem": ("andar2_b",
                           "sem slot andartras; passo de andar; "
                           "direcao so no movimento"),
    "andartras_calcanhar": ("andar3_b",
                            "sem slot andartras; passo de "
                            "andar; direcao so no movimento"),
    "virar_costas": ("virar2_b", ""),
    "rolamento_inicio": ("esquiva_b",
                         "rolamento sem slot proprio livre"),
    "rolamento_fim": ("levantar25_b", ""),
    "derrota_joelhos": ("cair_c", "cauda do cair/derrota"),
    "rekka2_cruzado": ("soco_c", "garra variante"),
    "rekka3_descendente": ("soco25_c",
                           "garra variante; folha le fim do "
                           "rasgo"),
    "garra_aerea_mergulho": ("pular_b",
                             "mergulho aereo em pular variante"),
    "entrada_chegada": ("idle2_c",
                        "andar variantes ocupadas pelas "
                        "t_*/x_*/andartras; chegada parando "
                        "em idle variante"),
    "vitoria_final": ("vitoria2_b", ""),
    "defender_agachado_impacto": ("bloquear_b", ""),
    "correr_passagem": ("correr_c", ""),
    "correr_contato": ("correr_d",
                       "pe sem contato claro na folha"),
    "esquiva_mergulho": ("esquiva_c", ""),
    "garra_baixa_varrida": ("agachar_c", ""),
    "dash_inicio": ("dash4_b", ""),
    "backdash_pouso": ("dash3_c", ""),
    "pular_subida": ("pular2_b", ""),
    "pouso_agachado": ("agachar2_c",
                       "agachar2_b ocupado pela t_aterrissar"),
    "taunt_garra_baixa": ("taunt_c", "sorriso marcado na folha"),
}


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
                           / f"y_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"y_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.258.0 y_* Darkness (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo3-darkness-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("guigo/")}
    alvos = []
    for pose in POSES:
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) == 24
    idle = Image.open(gfx / "darkness_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo3 3ds darkness: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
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
    manifesto = base / "tools/triplo3-darkness-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("guigo/")}
    destino_dir = base / "gamedata/sprites/guigo/skin1"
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
        reg = registros[f"guigo/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((0, pose_idx), 1000))
        reg["permille_base"] = base_perm
        reg["ch"] = 0
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo3 r36s guigo: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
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
    if sys.argv[1:] == ["triplo3-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo3-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo3_darkness_paridade_2026_12_26.py "
                 "triplo3-3ds|triplo3-r36s")
