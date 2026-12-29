#!/usr/bin/env python3
"""Triplo5 Sombra so5_* Mobile 0.309.0 -> 3DS/R36S. Slots derivado f152-f158/f169-f178 (17 livres; 7 sem slot, atlas esgotado), R36S slot variante livre, sem tocar levas anteriores, ticks/caixas intactos. 60%/40%, local sem subir. Uso: triplo5-3ds|triplo5-r36s"""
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
MOBILE_SOMBRA = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets"
                / "sprites/sombra/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "triplo5-sombra-2026-12-26/backups")

POSES = ('entrada_manto_surgindo', 'taunt_garra_chamando', 'vitoria_manto_aberto', 'tonto_capuz_baixo', 'derrota_manto_chao', 'andar_passo_manto', 'correr_inclinado_manto', 'pular_subindo_garra', 'rolamento_manto_bola', 'esquiva_manto_lateral', 'cair_manto_espalhado', 'levantar_garra_chao', 'rec_aerea_giro', 'max_aura_roxa', 'freada_garra_chao', 'apanhar_recua_manto', 'apanhar_aereo_giro', 'bloquear_manto_frente', 'agachar_manto_baixo', 'dash_tras_manto_voando', 'virar_manto_lado', 'pouso_manto_aberto', 'idle_garras_prontas', 'impacto_guarda_manto')

SLOT_3DS = {
    "entrada_manto_surgindo": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "taunt_garra_chamando": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "vitoria_manto_aberto": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "tonto_capuz_baixo": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "derrota_manto_chao": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "andar_passo_manto": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "correr_inclinado_manto": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "pular_subindo_garra": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "rolamento_manto_bola": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "esquiva_manto_lateral": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "cair_manto_espalhado": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "levantar_garra_chao": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "rec_aerea_giro": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "max_aura_roxa": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "freada_garra_chao": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "apanhar_recua_manto": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "apanhar_aereo_giro": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "bloquear_manto_frente": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "agachar_manto_baixo": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "dash_tras_manto_voando": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "virar_manto_lado": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "pouso_manto_aberto": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "idle_garras_prontas": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
    "impacto_guarda_manto": (None, "sem_slot", "SEM SLOT livre no atlas 3DS; nao aplicada no 3DS"),
}
SLOT_R36S = {
    "entrada_manto_surgindo": ("idle25_c", "slot variante/intermediario livre"),
    "taunt_garra_chamando": ("taunt15_c", "slot variante/intermediario livre"),
    "vitoria_manto_aberto": ("vitoria25", "slot variante/intermediario livre"),
    "tonto_capuz_baixo": ("tonto3_b", "slot variante/intermediario livre"),
    "derrota_manto_chao": ("cair25", "slot variante/intermediario livre"),
    "andar_passo_manto": ("correr3_b", "slot variante/intermediario livre"),
    "correr_inclinado_manto": ("correr_d", "slot variante/intermediario livre"),
    "pular_subindo_garra": ("pular15", "slot variante/intermediario livre"),
    "rolamento_manto_bola": ("esquiva2", "slot variante/intermediario livre"),
    "esquiva_manto_lateral": ("esquiva3", "slot variante/intermediario livre"),
    "cair_manto_espalhado": ("cair15", "slot variante/intermediario livre"),
    "levantar_garra_chao": ("tonto2_b", "slot variante/intermediario livre"),
    "rec_aerea_giro": ("cair2", "slot variante/intermediario livre"),
    "max_aura_roxa": ("agachar25", "slot variante/intermediario livre"),
    "freada_garra_chao": ("correr25_b", "slot variante/intermediario livre"),
    "apanhar_recua_manto": ("hit15", "slot variante/intermediario livre"),
    "apanhar_aereo_giro": ("hit2", "slot variante/intermediario livre"),
    "bloquear_manto_frente": ("bloquear2", "slot variante/intermediario livre"),
    "agachar_manto_baixo": ("agachar15", "slot variante/intermediario livre"),
    "dash_tras_manto_voando": ("dash3", "slot variante/intermediario livre"),
    "virar_manto_lado": ("dash4", "slot variante/intermediario livre"),
    "pouso_manto_aberto": ("pular25", "slot variante/intermediario livre"),
    "idle_garras_prontas": ("idle3", "slot variante/intermediario livre"),
    "impacto_guarda_manto": ("soco25_c", "slot variante/intermediario livre"),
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
        fonte = Image.open(MOBILE_SOMBRA
                           / f"so5_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"so5_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.309.0 so5_* Sombra (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo5-sombra-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-sombra-paridade-2026-12-26.json",
                     "historia-sombra-paridade-2026-12-26.json",
                     "triplo3-sombra-paridade-2026-12-26.json",
                     "triplo4-sombra-paridade-2026-12-26.json"):
        man_t = base / "tools" / nome_man
        if man_t.exists():
            t_ocupados |= {k.split("/", 1)[1] for k in
                           json.loads(man_t.read_text())["slots"]
                           if k.startswith("sombra/")}
    alvos = []
    for pose in POSES:
        rotulo, _sem, ressalva = SLOT_3DS[pose]
        if rotulo is None:
            print(" SEM SLOT 3DS", pose); continue
        assert rotulo not in t_ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo, ressalva))
    assert len({a[2] for a in alvos}) == 0
    idle = Image.open(gfx / "meio_sombra_10.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    _gravar(manifesto, "3ds", registros)
    print(f"triplo5 3ds sombra: 0/24 poses mapeadas (24 sem slot, atlas esgotado), "
          f"{feitos} slots regravados")
    for pose in POSES:
        if SLOT_3DS[pose][0] is None: continue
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
    manifesto = base / "tools/triplo5-sombra-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-sombra-paridade-2026-12-26.json",
                     "historia-sombra-paridade-2026-12-26.json",
                     "triplo3-sombra-paridade-2026-12-26.json",
                     "triplo4-sombra-paridade-2026-12-26.json"):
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
                            larg.get((11, pose_idx), 1000))
        reg["permille_base"] = base_perm
        reg["ch"] = 11
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"triplo5 r36s sombra: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo5-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo5-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo5_sombra_paridade_2026_12_26.py "
                 "triplo5-3ds|triplo5-r36s")
