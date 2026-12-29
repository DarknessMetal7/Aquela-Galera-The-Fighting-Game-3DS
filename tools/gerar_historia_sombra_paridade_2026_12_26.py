#!/usr/bin/env python3
"""Historia do Sombra (hs_*, Mobile 0.278.0) -> 3DS/R36S.
As 24 poses hs_* de cena entram na IMAGEM de slot derivado
livre (3DS: sombra_var livres + meio_sombra_15/16, trava
contra triplo e triplo2-sombra; R36S: meios/variantes
livres, ch=11), sem tocar slot das levas anteriores e sem
tick/caixa/dano/save novo. Cena 3DS le tokens FR_SD_*
proprios (atlas sombra residente; var nao carrega na cena
por heap do Old, declarado); R36S cena le os slots hs_*.
Folha gerada da folha D aprovada: nao e desenho a mao, sem
aprovacao do Guigo ainda, 60%/faltam 40%, local sem subir.
Manifesto: tools/historia-sombra-paridade-2026-12-26.json
em cada repo; reaplicar nao mexe (hash confere).
Uso: gerar_historia_sombra_paridade_2026_12_26.py historia-3ds|historia-r36s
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
MOBILE_SOMBRA = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets"
                   / "sprites/sombra/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "historia-sombra-2026-12-26/backups")

POSES = ("chega_passo olha_lua bracos_cruzados capuz_ajeita garras_abrem vira_guarda aponta_garra garra_chamando cabeca_baixa_respira garra_peito olhar_lateral guarda_rival cruzado_respiro transformacao_inicio_cena respira_fundo garra_levantada passo_frente guarda_baixa transformacao_meio_cena recua_susto avanca_garra comemora_garras_altas alivio_cruzado acena_turma").split()

# pose hs_* -> (slot 3DS, token cena, ressalva)
SLOT_3DS = {
    "chega_passo": ("sombra_var19", "FR_SD_ANDAR2", "hs em slot derivado; cena FR_SD proprio"),
    "olha_lua": ("sombra_var20", "FR_SD_GUARDA2", "hs em slot derivado; cena FR_SD proprio"),
    "bracos_cruzados": ("sombra_var21", "FR_SD_ASSINATURA", "hs em slot derivado; cena FR_SD proprio"),
    "capuz_ajeita": ("sombra_var22", "FR_SD_ASSIN_MEIO", "hs em slot derivado; cena FR_SD proprio"),
    "garras_abrem": ("sombra_var24", "FR_SD_GUARDA", "hs em slot derivado; cena FR_SD proprio"),
    "vira_guarda": ("sombra_var25", "FR_SD_VIRAR", "hs em slot derivado; cena FR_SD proprio"),
    "aponta_garra": ("sombra_var26", "FR_SD_D_GARRA", "hs em slot derivado; cena FR_SD proprio"),
    "garra_chamando": ("sombra_var27", "FR_SD_D_RETORNO", "hs em slot derivado; cena FR_SD proprio"),
    "cabeca_baixa_respira": ("sombra_var28", "FR_SD_TONTO", "hs em slot derivado; cena FR_SD proprio"),
    "garra_peito": ("sombra_var32", "FR_SD_BLOQUEAR", "hs em slot derivado; cena FR_SD proprio"),
    "olhar_lateral": ("sombra_var33", "FR_SD_VIRAR_MEIO", "hs em slot derivado; cena FR_SD proprio"),
    "guarda_rival": ("sombra_var34", "FR_SD_BLOQUEAR_RETORNO", "hs em slot derivado; cena FR_SD proprio"),
    "cruzado_respiro": ("sombra_var37", "FR_SD_BLOQUEAR_INICIO", "hs em slot derivado; cena FR_SD proprio"),
    "transformacao_inicio_cena": ("sombra_var38", "FR_SD_PULAR_TOPO", "hs em slot derivado; cena FR_SD proprio"),
    "respira_fundo": ("sombra_var39", "FR_SD_LEVANTAR", "hs em slot derivado; cena FR_SD proprio"),
    "garra_levantada": ("sombra_var41", "FR_SD_PULAR_SUB", "hs em slot derivado; cena FR_SD proprio"),
    "passo_frente": ("sombra_var42", "FR_SD_ANDAR3", "hs em slot derivado; cena FR_SD proprio"),
    "guarda_baixa": ("sombra_var47", "FR_SD_AGACHAR", "hs em slot derivado; cena FR_SD proprio"),
    "transformacao_meio_cena": ("sombra_var48", "FR_SD_PULAR_CAI", "hs em slot derivado; cena FR_SD proprio"),
    "recua_susto": ("sombra_var49", "FR_SD_APANHAR1", "hs em slot derivado; cena FR_SD proprio"),
    "avanca_garra": ("sombra_var51", "FR_SD_CORRER2", "hs em slot derivado; cena FR_SD proprio"),
    "comemora_garras_altas": ("sombra_var53", "FR_SD_PULAR_PREPARO", "hs em slot derivado; cena FR_SD proprio"),
    "alivio_cruzado": ("meio_sombra_15", "FR_SD_LEVANTAR2", "hs em slot derivado; cena FR_SD proprio"),
    "acena_turma": ("meio_sombra_16", "FR_SD_ANDAR1", "hs em slot derivado; cena FR_SD proprio"),
}
# pose hs_* -> (slot R36S, ressalva)
SLOT_R36S = {
    "chega_passo": ("andar15", ""),
    "olha_lua": ("idle15", ""),
    "bracos_cruzados": ("idle25", ""),
    "capuz_ajeita": ("taunt15", ""),
    "garras_abrem": ("taunt25", ""),
    "vira_guarda": ("virar", ""),
    "aponta_garra": ("taunt25_b", ""),
    "garra_chamando": ("taunt25_c", ""),
    "cabeca_baixa_respira": ("tonto3_c", ""),
    "garra_peito": ("vitoria15", ""),
    "olhar_lateral": ("virar2", ""),
    "guarda_rival": ("bloquear15", ""),
    "cruzado_respiro": ("bloquear25", ""),
    "transformacao_inicio_cena": ("taunt_c", ""),
    "respira_fundo": ("levantar15", ""),
    "garra_levantada": ("vitoria15_b", ""),
    "passo_frente": ("andar25", ""),
    "guarda_baixa": ("bloquear25_b", ""),
    "transformacao_meio_cena": ("especial25", ""),
    "recua_susto": ("hit25", ""),
    "avanca_garra": ("soco25", ""),
    "comemora_garras_altas": ("vitoria2_b", ""),
    "alivio_cruzado": ("levantar25", ""),
    "acena_turma": ("bloquear25_c", ""),
}


def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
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
                           / f"hs_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"hs_{pose}", "slot": rotulo,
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


def _ocupados(base):
    ocup = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-sombra-paridade-2026-12-26.json"):
        man = base / "tools" / nome_man
        if man.exists():
            ocup |= {k.split("/", 1)[1] for k in
                     json.loads(man.read_text())["slots"]
                     if k.startswith("sombra/")}
    return ocup


def _gravar(caminho, plataforma, registros):
    dados = {"data": "2026-12-26", "plataforma": plataforma,
             "fonte": "Mobile 0.278.0 hs_* Sombra historia "
                      "(24 poses de cena)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = (base / "tools"
                 / "historia-sombra-paridade-2026-12-26.json")
    anteriores = _anteriores(manifesto)
    ocupados = _ocupados(base)
    alvos = []
    for pose in POSES:
        rotulo, _tok, ressalva = SLOT_3DS[pose]
        assert rotulo not in ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo,
                      ressalva))
    assert len({a[2] for a in alvos}) == 24
    idle = Image.open(gfx / "sombra_f132.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    for pose in POSES:
        registros[f"sombra/{SLOT_3DS[pose][0]}"]["token"] = \
            SLOT_3DS[pose][1]
    _gravar(manifesto, "3ds", registros)
    print(f"historia 3ds sombra: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"sombra/{SLOT_3DS[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"], reg["token"],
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
        sha = hashlib.sha256(dados).hexdigest()
        print(f"gfx.zip: {len(entradas)} entradas, {len(dados)} "
              f"bytes, sha256 {sha}")
        rem = base / "tools/remontar_gfx.py"
        txt = rem.read_text()
        txt = re.sub(r"TAMANHO_ESPERADO = \d+",
                     f"TAMANHO_ESPERADO = {len(dados)}", txt)
        txt = re.sub(r'SHA256_ESPERADO = "[0-9a-f]+"',
                     f'SHA256_ESPERADO = "{sha}"', txt)
        txt = re.sub(r"gfx\.zip inteiro tem [\d.]+ bytes",
                     "gfx.zip inteiro tem "
                     + f"{len(dados):,}".replace(",", ".")
                     + " bytes", txt)
        rem.write_text(txt)
        wf = base / ".github/workflows/build.yml"
        wtxt = wf.read_text()
        wtxt = re.sub(r"gfx\.zip inteiro \([\d.]+ B\)",
                      "gfx.zip inteiro ("
                      + f"{len(dados):,}".replace(",", ".")
                      + " B)", wtxt)
        wf.write_text(wtxt)
        print("remontar_gfx.py + workflow atualizados")
    return registros


def aplicar_r36s():
    base = RAIZ / "r36s-ports/aquela-galera"
    manifesto = (base / "tools"
                 / "historia-sombra-paridade-2026-12-26.json")
    anteriores = _anteriores(manifesto)
    ocupados = _ocupados(base)
    destino_dir = base / "gamedata/sprites/sombra/skin1"
    alvos = []
    for pose in POSES:
        rotulo, ressalva = SLOT_R36S[pose]
        assert rotulo not in ocupados, (pose, rotulo)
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
    print(f"historia r36s sombra: 24 poses mapeadas, "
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
            mesclada[(reg["ch"], reg["pose_idx"])] = \
                reg["permille"]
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
    if sys.argv[1:] == ["historia-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["historia-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_historia_sombra_paridade_"
                 "2026_12_26.py historia-3ds|historia-r36s")
