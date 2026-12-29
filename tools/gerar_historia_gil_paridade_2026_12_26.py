#!/usr/bin/env python3
"""Historia do Gil Kurtinho (hg_*, Mobile 0.280.0) -> 3DS/R36S.
Molde: gerar_historia_rafael_paridade_2026_12_26.py. As 24
poses hg_* de cena entram na IMAGEM de slot derivado livre
(3DS: gil_f30-f59/f159-f168, trava contra triplo e
triplo2-gil; R36S: meios/variantes livres, ch=9), sem
tocar slot das levas anteriores e sem tick/caixa/dano/save
novo. Clip de cena referencia esses tokens so pro Gil;
na luta slots seguem intermediarios derivados (ressalvas).
Folha gerada da direcao aprovada 2026-12-24: nao e desenho
a mao, sem aprovacao do Guigo ainda, 60%/faltam 40%, local.
Manifesto: tools/historia-gil-paridade-2026-12-26.json
em cada repo; reaplicar nao mexe (hash confere).
Uso: gerar_historia_gil_paridade_2026_12_26.py historia-3ds|historia-r36s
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
MOBILE_GIL = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets"
                   / "sprites/gil/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "historia-gil-2026-12-26/backups")

POSES = ['chega_passo', 'olha_lua', 'bracos_cruzados', 'ajeita_cabelo', 'mao_chamando', 'vira_guarda', 'aponta_rival', 'chama_mao', 'cabeca_baixa_respira', 'palma_peito', 'olhar_lateral', 'guarda_rival', 'cruzado_respiro', 'respira_fundo', 'palma_levantada', 'passo_frente', 'guarda_baixa', 'ajeita_corrente', 'recua_susto', 'avanca_palma', 'comemora_bracos_altos', 'alivio_maos_joelhos', 'acena_turma', 'riso_final']

SLOT_3DS = {
    "chega_passo": ("gil_f32", "FR_ANDAR2", "DERIVADO: cena em slot derivado"),
    "olha_lua": ("gil_f31", "FR_IDLE3", "DERIVADO: cena em slot derivado"),
    "bracos_cruzados": ("gil_f46", "FR_IDLE_MEIO", "DERIVADO: cena em slot derivado"),
    "ajeita_cabelo": ("gil_f57", "FR_TAUNT_MEIO", "DERIVADO: cena em slot derivado"),
    "mao_chamando": ("gil_f44", "FR_TAUNT2", "DERIVADO: cena em slot derivado"),
    "vira_guarda": ("gil_f30", "FR_IDLE2", "DERIVADO: cena em slot derivado"),
    "aponta_rival": ("gil_f37", "FR_SOCO2", "DERIVADO: cena em slot derivado"),
    "chama_mao": ("gil_f39", "FR_ESP2", "DERIVADO: cena em slot derivado"),
    "cabeca_baixa_respira": ("gil_f59", "FR_TONTO_MEIO", "DERIVADO: cena em slot derivado"),
    "palma_peito": ("gil_f45", "FR_VITORIA2", "DERIVADO: cena em slot derivado"),
    "olhar_lateral": ("gil_f161", "FR_AGACHAR_RETORNO", "DERIVADO: cena em slot derivado"),
    "guarda_rival": ("gil_f163", "FR_BLOQUEAR_RETORNO", "DERIVADO: cena em slot derivado"),
    "cruzado_respiro": ("gil_f160", "FR_AGACHAR_INICIO", "DERIVADO: cena em slot derivado"),
    "respira_fundo": ("gil_f54", "FR_CAIR_MEIO", "DERIVADO: cena em slot derivado"),
    "palma_levantada": ("gil_f164", "FR_PULAR_PREPARO", "DERIVADO: cena em slot derivado"),
    "passo_frente": ("gil_f168", "FR_LEVANTAR_MEIO2", "DERIVADO: cena em slot derivado"),
    "guarda_baixa": ("gil_f34", "FR_CORRER2", "DERIVADO: cena em slot derivado"),
    "ajeita_corrente": ("gil_f165", "FR_POUSO_MEIO", "DERIVADO: cena em slot derivado"),
    "recua_susto": ("gil_f159", "FR_CORRER_RETORNO", "DERIVADO: cena em slot derivado"),
    "avanca_palma": ("gil_f166", "FR_APANHAR_FUNDO", "DERIVADO: cena em slot derivado"),
    "comemora_bracos_altos": ("gil_f167", "FR_CAIR_TOMBANDO", "DERIVADO: cena em slot derivado"),
    "alivio_maos_joelhos": ("gil_f58", "FR_VITORIA_MEIO", "DERIVADO: cena em slot derivado"),
    "acena_turma": ("gil_f43", "FR_CAIR2", "DERIVADO: cena em slot derivado"),
    "riso_final": ("gil_f40", "FR_HIT3", "DERIVADO: cena em slot derivado"),
}
SLOT_R36S = {
    "chega_passo": ("andar15", "DERIVADO: cena em slot derivado"),
    "olha_lua": ("idle15", "DERIVADO: cena em slot derivado"),
    "bracos_cruzados": ("idle25", "DERIVADO: cena em slot derivado"),
    "ajeita_cabelo": ("taunt15", "DERIVADO: cena em slot derivado"),
    "mao_chamando": ("taunt25", "DERIVADO: cena em slot derivado"),
    "vira_guarda": ("virar", "DERIVADO: cena em slot derivado"),
    "aponta_rival": ("taunt25_b", "DERIVADO: cena em slot derivado"),
    "chama_mao": ("taunt25_c", "DERIVADO: cena em slot derivado"),
    "cabeca_baixa_respira": ("tonto3_c", "DERIVADO: cena em slot derivado"),
    "palma_peito": ("vitoria15", "DERIVADO: cena em slot derivado"),
    "olhar_lateral": ("virar2", "DERIVADO: cena em slot derivado"),
    "guarda_rival": ("bloquear15", "DERIVADO: cena em slot derivado"),
    "cruzado_respiro": ("bloquear25", "DERIVADO: cena em slot derivado"),
    "respira_fundo": ("taunt_c", "DERIVADO: cena em slot derivado"),
    "palma_levantada": ("levantar15", "DERIVADO: cena em slot derivado"),
    "passo_frente": ("vitoria15_b", "DERIVADO: cena em slot derivado"),
    "guarda_baixa": ("andar25", "DERIVADO: cena em slot derivado"),
    "ajeita_corrente": ("bloquear25_b", "DERIVADO: cena em slot derivado"),
    "recua_susto": ("especial25", "DERIVADO: cena em slot derivado"),
    "avanca_palma": ("hit25", "DERIVADO: cena em slot derivado"),
    "comemora_bracos_altos": ("soco25", "DERIVADO: cena em slot derivado"),
    "alivio_maos_joelhos": ("vitoria2_b", "DERIVADO: cena em slot derivado"),
    "acena_turma": ("levantar25", "DERIVADO: cena em slot derivado"),
    "riso_final": ("bloquear25_c", "DERIVADO: cena em slot derivado"),
}



def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
    feitos = 0
    pasta_backup.mkdir(parents=True, exist_ok=True)
    for pose, destino, rotulo, ressalva in alvos:
        chave = f"gil/{rotulo}"
        atual = hashlib.md5(destino.read_bytes()).hexdigest()
        antes_reg = anteriores.get(chave)
        if antes_reg and antes_reg.get("depois") == atual:
            registros[chave] = antes_reg
            continue
        copia = pasta_backup / destino.name
        if not copia.exists():
            copia.write_bytes(destino.read_bytes())
        fonte = Image.open(MOBILE_GIL
                           / f"hg_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"hg_{pose}", "slot": rotulo,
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
                     "triplo2-gil-paridade-2026-12-26.json"):
        man = base / "tools" / nome_man
        if man.exists():
            ocup |= {k.split("/", 1)[1] for k in
                     json.loads(man.read_text())["slots"]
                     if k.startswith("gil/")}
    return ocup


def _gravar(caminho, plataforma, registros):
    dados = {"data": "2026-12-26", "plataforma": plataforma,
             "fonte": "Mobile 0.280.0 hg_* Gil historia "
                      "(24 poses de cena)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = (base / "tools"
                 / "historia-gil-paridade-2026-12-26.json")
    anteriores = _anteriores(manifesto)
    ocupados = _ocupados(base)
    alvos = []
    for pose in POSES:
        rotulo, _tok, ressalva = SLOT_3DS[pose]
        assert rotulo not in ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo,
                      ressalva))
    assert len({a[2] for a in alvos}) == 24
    idle = Image.open(gfx / "gil_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    for pose in POSES:
        registros[f"gil/{SLOT_3DS[pose][0]}"]["token"] = \
            SLOT_3DS[pose][1]
    _gravar(manifesto, "3ds", registros)
    print(f"historia 3ds gil: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"gil/{SLOT_3DS[pose][0]}"]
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
                 / "historia-gil-paridade-2026-12-26.json")
    anteriores = _anteriores(manifesto)
    ocupados = _ocupados(base)
    destino_dir = base / "gamedata/sprites/gil-marvila/skin1"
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
        reg = registros[f"gil/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((9, pose_idx), 1000))
        reg["permille_base"] = base_perm
        reg["ch"] = 9
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"historia r36s gil: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"gil/{SLOT_R36S[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"],
              reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"],
              "permille", reg["permille_base"], "->",
              reg["permille"])
    if feitos:
        partes = sorted((base / "tools").glob(
            "sprites-gil-marvila-parte*.zip"))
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
                    z.write(p, f"gamedata/sprites/gil-marvila/skin1/"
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
        sys.exit("uso: gerar_historia_gil_paridade_"
                 "2026_12_26.py historia-3ds|historia-r36s")
