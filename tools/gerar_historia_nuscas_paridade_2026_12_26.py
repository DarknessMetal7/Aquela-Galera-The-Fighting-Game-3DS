#!/usr/bin/env python3
"""Historia do Nuscas (hn_*, Mobile 0.274.0) -> 3DS/R36S.
Molde: gerar_historia_nuscas_paridade_2026_12_26.py. As 24
poses hn_* de cena entram na IMAGEM de slot derivado livre
(3DS: nuscas_f30-f59/f159-f168, trava contra triplo e
triplo2-nuscas; R36S: meios/variantes livres, ch=2), sem
tocar slot das levas anteriores e sem tick/caixa/dano/save
novo. Clip de cena referencia esses tokens so pro Nuscas;
na luta slots seguem intermediarios derivados (ressalvas).
Folha gerada da folha D aprovada: nao e desenho a mao, sem
aprovacao do Guigo ainda, 60%/faltam 40%, local sem subir.
Manifesto: tools/historia-nuscas-paridade-2026-12-26.json
em cada repo; reaplicar nao mexe (hash confere).
Uso: gerar_historia_nuscas_paridade_2026_12_26.py historia-3ds|historia-r36s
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
MOBILE_NUSCAS = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets"
                   / "sprites/nuscas/skin1")
BACKUPS = (RAIZ / "jogo-luta-3ds/mobile/tools"
           / "historia-nuscas-2026-12-26/backups")

POSES = ("chega_passo olha_cima bracos_cruzados "
         "ajeita_camiseta respira_calmo vira_guarda "
         "aponta_rival mao_chamando cabeca_baixa_respira "
         "mao_peito olhar_lateral guarda_rival "
         "cruzado_respiro esfrega_maos respira_fundo "
         "mao_levantada passo_frente guarda_baixa "
         "samambaia_prep_cena recua_susto avanca_palma "
         "comemora_bracos_altos alivio_maos_joelhos "
         "acena_turma").split()

# pose hn_* -> (slot 3DS, token FR, ressalva)
SLOT_3DS = {
    "chega_passo": ("nuscas_f32", "FR_ANDAR2", ""),
    "olha_cima": ("nuscas_f31", "FR_IDLE3", ""),
    "bracos_cruzados": ("nuscas_f46", "FR_IDLE_MEIO", ""),
    "ajeita_camiseta": ("nuscas_f57", "FR_TAUNT_MEIO", ""),
    "respira_calmo": ("nuscas_f44", "FR_TAUNT2",
                     "respira em taunt variante"),
    "vira_guarda": ("nuscas_f30", "FR_IDLE2", ""),
    "aponta_rival": ("nuscas_f37", "FR_SOCO2",
                     "DERIVADO: aponta em soco variante"),
    "mao_chamando": ("nuscas_f39", "FR_ESP2",
                     "DERIVADO: chamando em especial variante"),
    "cabeca_baixa_respira": ("nuscas_f59", "FR_TONTO_MEIO",
                             "cabeca baixa em tonto meio"),
    "mao_peito": ("nuscas_f45", "FR_VITORIA2", ""),
    "olhar_lateral": ("nuscas_f161", "FR_AGACHAR_RETORNO",
                      "DERIVADO: costas em agachar retorno"),
    "guarda_rival": ("nuscas_f163", "FR_BLOQUEAR_RETORNO",
                     "guarda em bloquear retorno"),
    "cruzado_respiro": ("nuscas_f160", "FR_AGACHAR_INICIO",
                        "DERIVADO: cruzado em agachar inicio"),
    "esfrega_maos": ("nuscas_f54", "FR_CAIR_MEIO",
                       "DERIVADO: esfrega em cair meio"),
    "respira_fundo": ("nuscas_f164", "FR_PULAR_PREPARO",
                      "DERIVADO: respira em pular preparo"),
    "mao_levantada": ("nuscas_f168", "FR_LEVANTAR_MEIO2",
                        "DERIVADO: mao alta em levantar meio"),
    "passo_frente": ("nuscas_f34", "FR_CORRER2",
                     "passo em correr variante"),
    "guarda_baixa": ("nuscas_f165", "FR_POUSO_MEIO",
                     "DERIVADO: guarda baixa em pouso meio"),
    "samambaia_prep_cena": ("nuscas_f159", "FR_CORRER_RETORNO",
                          "DERIVADO: prep samambaia em correr "
                          "retorno"),
    "recua_susto": ("nuscas_f166", "FR_APANHAR_FUNDO", ""),
    "avanca_palma": ("nuscas_f167", "FR_CAIR_TOMBANDO",
                     "DERIVADO: palma em cair tombando"),
    "comemora_bracos_altos": ("nuscas_f58", "FR_VITORIA_MEIO",
                              ""),
    "alivio_maos_joelhos": ("nuscas_f43", "FR_CAIR2",
                            "DERIVADO: alivio em cair variante"),
    "acena_turma": ("nuscas_f40", "FR_HIT3",
                    "DERIVADO: aceno em hit variante; mao "
                    "aberta"),
}
# pose hn_* -> (slot R36S, ressalva); meios/variantes livres
SLOT_R36S = {
    "chega_passo": ("andar15", ""),
    "olha_cima": ("idle15", ""),
    "bracos_cruzados": ("idle25", ""),
    "ajeita_camiseta": ("taunt15", ""),
    "respira_calmo": ("taunt25", "respira em taunt variante"),
    "vira_guarda": ("virar", ""),
    "aponta_rival": ("taunt25_b", "aponta em taunt variante"),
    "mao_chamando": ("taunt25_c", "chamando em taunt variante"),
    "cabeca_baixa_respira": ("tonto3_c",
                             "cabeca baixa em tonto"),
    "mao_peito": ("vitoria15", ""),
    "olhar_lateral": ("virar2", "costas parciais"),
    "guarda_rival": ("bloquear15", "guarda em bloquear meio"),
    "cruzado_respiro": ("bloquear25",
                        "cruzado em bloquear meio"),
    "esfrega_maos": ("taunt_c", ""),
    "respira_fundo": ("levantar15", "respira em levantar meio"),
    "mao_levantada": ("vitoria15_b",
                        "mao alta em vitoria variante"),
    "passo_frente": ("andar25", ""),
    "guarda_baixa": ("bloquear25_b",
                     "guarda baixa em bloquear"),
    "samambaia_prep_cena": ("especial25", "prep samambaia em especial meio"),
    "recua_susto": ("hit25", ""),
    "avanca_palma": ("soco25", "palma em soco meio"),
    "comemora_bracos_altos": ("vitoria2_b", ""),
    "alivio_maos_joelhos": ("levantar25",
                            "alivio em levantar meio"),
    "acena_turma": ("bloquear25_c",
                    "aceno em bloquear variante; mao aberta"),
}


def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
    feitos = 0
    pasta_backup.mkdir(parents=True, exist_ok=True)
    for pose, destino, rotulo, ressalva in alvos:
        chave = f"nuscas/{rotulo}"
        atual = hashlib.md5(destino.read_bytes()).hexdigest()
        antes_reg = anteriores.get(chave)
        if antes_reg and antes_reg.get("depois") == atual:
            registros[chave] = antes_reg
            continue
        copia = pasta_backup / destino.name
        if not copia.exists():
            copia.write_bytes(destino.read_bytes())
        fonte = Image.open(MOBILE_NUSCAS
                           / f"hn_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"hn_{pose}", "slot": rotulo,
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
                     "triplo2-nuscas-paridade-2026-12-26.json"):
        man = base / "tools" / nome_man
        if man.exists():
            ocup |= {k.split("/", 1)[1] for k in
                     json.loads(man.read_text())["slots"]
                     if k.startswith("nuscas/")}
    return ocup


def _gravar(caminho, plataforma, registros):
    dados = {"data": "2026-12-26", "plataforma": plataforma,
             "fonte": "Mobile 0.265.0 hn_* Batuta historia "
                      "(24 poses de cena)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = (base / "tools"
                 / "historia-nuscas-paridade-2026-12-26.json")
    anteriores = _anteriores(manifesto)
    ocupados = _ocupados(base)
    alvos = []
    for pose in POSES:
        rotulo, _tok, ressalva = SLOT_3DS[pose]
        assert rotulo not in ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo,
                      ressalva))
    assert len({a[2] for a in alvos}) == 24
    idle = Image.open(gfx / "nuscas_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    for pose in POSES:
        registros[f"nuscas/{SLOT_3DS[pose][0]}"]["token"] = \
            SLOT_3DS[pose][1]
    _gravar(manifesto, "3ds", registros)
    print(f"historia 3ds nuscas: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"nuscas/{SLOT_3DS[pose][0]}"]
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
                 / "historia-nuscas-paridade-2026-12-26.json")
    anteriores = _anteriores(manifesto)
    ocupados = _ocupados(base)
    destino_dir = base / "gamedata/sprites/nuscas/skin1"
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
        reg = registros[f"nuscas/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((2, pose_idx), 1000))
        reg["permille_base"] = base_perm
        reg["ch"] = 2
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"historia r36s nuscas: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"nuscas/{SLOT_R36S[pose][0]}"]
        print(" ", reg["pose"], "->", reg["slot"],
              reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"],
              "permille", reg["permille_base"], "->",
              reg["permille"])
    if feitos:
        partes = sorted((base / "tools").glob(
            "sprites-nuscas-parte*.zip"))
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
                    z.write(p, f"gamedata/sprites/nuscas/skin1/"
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
        sys.exit("uso: gerar_historia_nuscas_paridade_"
                 "2026_12_26.py historia-3ds|historia-r36s")
