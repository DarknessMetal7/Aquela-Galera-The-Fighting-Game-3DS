#!/usr/bin/env python3
"""Triplo 2 do Darkness (x_*, Mobile 0.256.0) -> 3DS/R36S.

Adaptacao do modo triplo-* de gerar_paridade_video_2026_12_25.py
(molde importado da mesma pasta: _encaixar_triplo,
limpar_fragmentos): as 24 poses x_* do Darkness entram na IMAGEM
de um slot variante/meio LIVRE da mesma familia semantica (sem
tocar slot ja ocupado pelas t_* de 2026-12-25), sem token/clip/
tick/caixa/dano/save novo. Escala pela fracao de conteudo do
canvas (altura da pose relativa ao idle 440 do Mobile), pes na
base do slot; pose larga alarga o canvas ate 2,2x sem deformar
(R36S: permille LARG_POSE_LARGA multiplicado pelo mesmo fator,
emitido no manifesto + tabela mesclada pra colar no main.c).
So o Darkness; Jhonatan fora. Folha gerada da referencia
aprovada: nao e desenho a mao nem igual ao video, nao declara
pronto (60%/faltam 40%), local sem subir.
Manifesto: tools/triplo2-paridade-2026-12-26.json em cada repo;
reaplicar sem regenerar nao mexe (hash confere).
Uso: gerar_triplo2_paridade_2026_12_26.py triplo2-3ds|triplo2-r36s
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
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools/triplo2-2026-12-26"
           / "backups")

POSES = ("virar_meio tonto_cambaleio bloquear_agachado "
         "apanhar_agachado apanhar_aereo cair_costas "
         "levantar_rolando esquiva_rolamento dash_fim correr_freio "
         "garra_curta_recupera chute_recupera garras_cruzadas_fim "
         "especial_recupera super_carga_profunda super_recupera "
         "teleporte_saindo teleporte_chegando entrada_passo "
         "taunt_garra_alta vitoria_cabelo idle_peso ko_deitado "
         "varrida_recupera").split()

# pose x_* -> (arquivo slot 3DS, semantica do slot, ressalva)
# slots livres: var 40 + meio 25 (t_* ocupou 21 var + 3 meio)
SLOT_3DS = {
    "virar_meio": ("darkness_var25", "andar2_b",
                   "sem slot virar livre; passo de andar"),
    "tonto_cambaleio": ("darkness_var26", "tonto_b", ""),
    "bloquear_agachado": ("darkness_var54", "bloquear2_b",
                          "bloquear variante; sem bloquear "
                          "agachado livre"),
    "apanhar_agachado": ("darkness_var06", "hit_b",
                         "sem apanhar agachado; hit variante"),
    "apanhar_aereo": ("darkness_var28", "hit2_b", ""),
    "cair_costas": ("darkness_var00", "cair_b", ""),
    "levantar_rolando": ("darkness_var09", "levantar_b", ""),
    "esquiva_rolamento": ("meio_darkness_12", "agachar_b",
                          "esquiva baixa/rolamento meio"),
    "dash_fim": ("meio_darkness_15", "correr_b",
                 "slot dash meio ocupado pela t_dash_frente"),
    "correr_freio": ("darkness_var46", "correr_c",
                     "correr_b ocupado pela t_correr_impulso"),
    "garra_curta_recupera": ("darkness_var52", "soco2_b",
                             "recupera sem slot livre; garra "
                             "variante"),
    "chute_recupera": ("darkness_var33", "andar3_b",
                       "todos os slots chute ocupados pelas t_*; "
                       "passo de perna"),
    "garras_cruzadas_fim": ("darkness_var18", "dedicada_c", ""),
    "especial_recupera": ("darkness_var60", "dedicada_c",
                          "especial var ocupados pelas t_*; "
                          "assinatura variante"),
    "super_carga_profunda": ("darkness_var17", "dedicada_prep_c",
                             "carga assinatura variante"),
    "super_recupera": ("darkness_var11", "idle15",
                       "exausto em pe; sem super recupera livre"),
    "teleporte_saindo": ("darkness_var21", "idle_c",
                         "sem slot teleporte no 3DS; some do idle"),
    "teleporte_chegando": ("darkness_var32", "andar_c",
                           "chega avancando"),
    "entrada_passo": ("darkness_var27", "andar_b", ""),
    "taunt_garra_alta": ("darkness_var16", "taunt_c", ""),
    "vitoria_cabelo": ("meio_darkness_06", "vitoria_b", ""),
    "idle_peso": ("darkness_var10", "idle2_b", ""),
    "ko_deitado": ("darkness_var49", "cair_e",
                   "cauda do cair/derrota"),
    "varrida_recupera": ("darkness_var13", "agachar15",
                         "varrida var14 ocupado pela t_varrida"),
}
# pose x_* -> (slot R36S, ressalva); derivados _b/_c livres
SLOT_R36S = {
    "virar_meio": ("virar_b", ""),
    "tonto_cambaleio": ("tonto_b", ""),
    "bloquear_agachado": ("bloquear2_c",
                          "bloquear variante; sem bloquear "
                          "agachado livre"),
    "apanhar_agachado": ("hit_b",
                         "sem apanhar agachado; hit variante"),
    "apanhar_aereo": ("hit2_b", ""),
    "cair_costas": ("cair_b", ""),
    "levantar_rolando": ("levantar_b", ""),
    "esquiva_rolamento": ("esquiva2_b",
                          "esquiva2_c ocupado pela "
                          "t_rolamento_meio"),
    "dash_fim": ("dash_b",
                 "dash2_b/dash3_b ocupados pelas t_*"),
    "correr_freio": ("correr25_b",
                     "correr_b ocupado pela t_correr_impulso"),
    "garra_curta_recupera": ("soco15_b",
                             "soco_b ocupado pela t_garra_cruzada"),
    "chute_recupera": ("chute2_b",
                       "chute_b/15/25/3_b ocupados pelas t_*"),
    "garras_cruzadas_fim": ("especial2_c",
                            "assinatura variante"),
    "especial_recupera": ("especial_c",
                          "especial_b/2_b ocupados pelas t_*"),
    "super_carga_profunda": ("especial15_c",
                             "carga assinatura variante"),
    "super_recupera": ("idle25_b",
                       "exausto em pe; sem super recupera livre"),
    "teleporte_saindo": ("idle_b",
                         "sem slot teleporte no R36S; some do idle"),
    "teleporte_chegando": ("andar25_b", "chega avancando"),
    "entrada_passo": ("andar_b", ""),
    "taunt_garra_alta": ("taunt_b", ""),
    "vitoria_cabelo": ("vitoria_b",
                       "vitoria15_b ocupado pela t_vitoria_garra"),
    "idle_peso": ("idle2_b", ""),
    "ko_deitado": ("cair25_b", "cauda do cair/derrota"),
    "varrida_recupera": ("agachar25_b",
                         "agachar_b/2_b ocupados pelas t_*"),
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
             "fonte": "Mobile 0.256.0 x_* Darkness (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo2-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    man_t = base / "tools/triplo-paridade-2026-12-25.json"
    if man_t.exists():
        t_ocupados = {k.split("/", 1)[1] for k in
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
    print(f"triplo2 3ds darkness: 24 poses mapeadas, "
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
    manifesto = base / "tools/triplo2-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    man_t = base / "tools/triplo-paridade-2026-12-25.json"
    if man_t.exists():
        t_ocupados = {k.split("/", 1)[1] for k in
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
    print(f"triplo2 r36s guigo: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo2-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo2-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo2_paridade_2026_12_26.py "
                 "triplo2-3ds|triplo2-r36s")
