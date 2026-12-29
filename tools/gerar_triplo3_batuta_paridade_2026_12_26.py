#!/usr/bin/env python3
"""Triplo 3 do Batuta (z_*, Mobile 0.259.0) -> 3DS/R36S.

Molde: gerar_triplo2_batuta_paridade_2026_12_26.py: as 24 poses
z_* do Batuta entram na IMAGEM de um slot variante/meio LIVRE da
mesma familia semantica (sem tocar slot das 264 t_* nem das x_*
anteriores), sem token/clip/tick/caixa/dano/save novo.
3DS Batuta livres antes: 18 var + 16 meio; usados 15 var + 9
meio, restam 3 var + 7 meio. R36S rodolpho segue 187 PNG.
Escala pela fracao de conteudo do canvas, pes na base do slot;
pose larga alarga o canvas ate 2,2x sem deformar (R36S: permille
LARG_POSE_LARGA ch=1 multiplicado pelo mesmo fator, emitido no
manifesto + tabela mesclada pra colar no main.c). So o Batuta;
Jhonatan fora. Ressalvas das folhas: dash freada le avanco;
chute baixo recolhendo quase passo; soco pesado carga sem
tatuagem no punho. Folha gerada da referencia aprovada: nao e
desenho a mao nem igual ao video (60%/40%), local sem subir.
Manifesto: tools/triplo3-batuta-paridade-2026-12-26.json em
cada repo; reaplicar sem regenerar nao mexe (hash confere).
Uso: gerar_triplo3_batuta_paridade_2026_12_26.py triplo3-3ds|triplo3-r36s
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
           / "triplo3-batuta-2026-12-26/backups")

POSES = ("idle_exalando_guarda_aberta idle_peso_trocado "
         "dash_frente_freada backdash_pouso agachar_descendo "
         "agachar_subindo defender_impacto_forte "
         "defender_agachado_impacto pular_subida_joelhos "
         "pular_queda pouso_joelho_mao_chao "
         "apanhar_rosto_virando apanhar_corpo_dobrando "
         "cair_girando levantar_apoiando_mao "
         "soco_aereo_descendente soco_pesado_carga "
         "chute_baixo_recolhendo chute_aereo_joelho "
         "ombrada_impacto_avancado super_carga_profunda "
         "super_recuperacao taunt_chamando "
         "ko_sentado_encostado").split()

# pose z_* -> (arquivo slot 3DS, semantica do slot, ressalva)
# batuta livres: 18 var + 16 meio (t_* 24 + x_* 24 ocupados)
SLOT_3DS = {
    "idle_exalando_guarda_aberta": ("batuta_var10", "idle2_b", ""),
    "idle_peso_trocado": ("batuta_var20", "idle2_c", ""),
    "dash_frente_freada": ("batuta_var48", "correr_d",
                           "dash meios ocupados t_*/x_*; correr "
                           "variante; folha le avanco"),
    "backdash_pouso": ("batuta_var05", "pular2_b",
                       "pouso pra tras em pular variante"),
    "agachar_descendo": ("meio_batuta_23", "agachar_c", ""),
    "agachar_subindo": ("meio_batuta_21", "idle_c",
                        "subindo pra idle variante"),
    "defender_impacto_forte": ("batuta_var34", "andar2_c",
                               "sem bloquear livre; postura "
                               "empurrada em andar variante"),
    "defender_agachado_impacto": ("meio_batuta_22", "idle2_c",
                                  "sem bloquear/agachar livre; "
                                  "guarda baixa em idle variante"),
    "pular_subida_joelhos": ("batuta_var08", "pular_b", ""),
    "pular_queda": ("batuta_var22", "pular_c", ""),
    "pouso_joelho_mao_chao": ("meio_batuta_00", "cair_b",
                              "pouso fundo em cair variante"),
    "apanhar_rosto_virando": ("meio_batuta_04", "hit_b", ""),
    "apanhar_corpo_dobrando": ("meio_batuta_16", "hit_c", ""),
    "cair_girando": ("batuta_var03", "cair15", ""),
    "levantar_apoiando_mao": ("meio_batuta_25", "levantar_c", ""),
    "soco_aereo_descendente": ("meio_batuta_27", "correr25",
                               "soco ocupados t_*/x_*; mergulho "
                               "aereo em correr variante"),
    "soco_pesado_carga": ("batuta_var37", "idle2_c",
                          "carga em pe; punho sem tatuagem"),
    "chute_baixo_recolhendo": ("batuta_var53", "chute2_c",
                               "folha le quase passo"),
    "chute_aereo_joelho": ("batuta_var33", "andar3_b",
                           "chute/pular ocupados; joelho "
                           "avancando em passo variante"),
    "ombrada_impacto_avancado": ("batuta_var42", "idle2_b",
                                 "especial/dedicada ocupados; "
                                 "ombrada em idle variante"),
    "super_carga_profunda": ("batuta_var47", "idle2_d",
                             "carga baixa em idle variante"),
    "super_recuperacao": ("batuta_var24", "idle3_b",
                          "exausto em idle variante"),
    "taunt_chamando": ("batuta_var16", "taunt_c", ""),
    "ko_sentado_encostado": ("meio_batuta_13", "cair25",
                             "cauda do cair/derrota"),
}
# pose z_* -> (slot R36S, ressalva); variantes _b/_c/_d livres
SLOT_R36S = {
    "idle_exalando_guarda_aberta": ("idle_b", ""),
    "idle_peso_trocado": ("idle2_b", ""),
    "dash_frente_freada": ("dash_b",
                           "dash2_b da t_dash_frente; folha le "
                           "avanco"),
    "backdash_pouso": ("dash3_c",
                       "dash3_b da t_backdash"),
    "agachar_descendo": ("agachar_b", ""),
    "agachar_subindo": ("agachar_c", ""),
    "defender_impacto_forte": ("bloquear_c",
                               "bloquear_b da x_recuo, "
                               "bloquear15_b da t_defender"),
    "defender_agachado_impacto": ("bloquear2_b", ""),
    "pular_subida_joelhos": ("pular_b", ""),
    "pular_queda": ("pular2_b", ""),
    "pouso_joelho_mao_chao": ("cair2_b",
                              "pouso fundo em cair variante"),
    "apanhar_rosto_virando": ("hit_b", ""),
    "apanhar_corpo_dobrando": ("hit2_b", ""),
    "cair_girando": ("cair15_b", ""),
    "levantar_apoiando_mao": ("levantar25_b",
                              "levantar_b da x_rolamento_fim, "
                              "levantar15_b da t_levantar"),
    "soco_aereo_descendente": ("esquiva_c",
                               "soco ocupados t_*/x_*; mergulho "
                               "descendente em esquiva variante"),
    "soco_pesado_carga": ("idle3_b",
                          "soco ocupados t_*/x_*; carga em pe; "
                          "punho sem tatuagem"),
    "chute_baixo_recolhendo": ("chute2_b",
                               "folha le quase passo"),
    "chute_aereo_joelho": ("chute3_b", ""),
    "ombrada_impacto_avancado": ("dash2_c",
                                 "especial ocupados; ombrada "
                                 "avancando em dash variante"),
    "super_carga_profunda": ("idle2_c",
                             "carga baixa em idle variante"),
    "super_recuperacao": ("idle25_b",
                          "exausto em idle variante"),
    "taunt_chamando": ("taunt_b", ""),
    "ko_sentado_encostado": ("cair25_b",
                             "cauda do cair/derrota; slot "
                             "baixo, escala do molde t_"),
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
                           / f"z_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"z_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.259.0 z_* Batuta (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo3-batuta-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot z pode ser slot t_*/x_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-batuta-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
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
    print(f"triplo3 3ds batuta: 24 poses mapeadas, "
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
    manifesto = base / "tools/triplo3-batuta-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-batuta-paridade-2026-12-26.json"):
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
    print(f"triplo3 r36s rodolpho: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo3-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo3-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo3_batuta_paridade_2026_12_26.py "
                 "triplo3-3ds|triplo3-r36s")
