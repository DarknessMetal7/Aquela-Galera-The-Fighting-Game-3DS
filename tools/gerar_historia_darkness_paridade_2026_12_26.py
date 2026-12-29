#!/usr/bin/env python3
"""Historia do Darkness (h_*, Mobile 0.264.0) -> 3DS/R36S.

Molde: gerar_triplo4_darkness_paridade_2026_12_26.py. As 24
poses h_* de cena (inicio/rival/penultimo/chefao-final)
entram na IMAGEM de slot derivado livre da familia mais
proxima (3DS: meios/transicoes f46-f194, var/meio livres do
Darkness sao 0; R36S: meios/variantes livres), sem tocar
slot das levas t/x/y/k anteriores (trava contra manifestos)
e sem tick/caixa/dano/save novo. O clip de cena novo
(CENA_HISTORIA) referencia esses tokens so pro Darkness;
na luta os slots seguem como intermediarios derivados
(ressalvas semanticas no manifesto). Escala pela fracao de
conteudo, pes na base; R36S permille LARG_POSE_LARGA ch=0.
Folha gerada da opcao D aprovada: nao e desenho a mao, sem
aprovacao do Guigo ainda, 60%/faltam 40%, local sem subir.
Manifesto: tools/historia-darkness-paridade-2026-12-26.json
em cada repo; reaplicar nao mexe (hash confere).
Uso: gerar_historia_darkness_paridade_2026_12_26.py historia-3ds|historia-r36s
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
           / "historia-darkness-2026-12-26/backups")

POSES = ("chega_passo olha_lua bracos_cruzados estala_dedos "
         "garras_abrem vira_guarda aponta_garra espera_cruzado "
         "cabeca_baixa_pensa garra_peito olhar_lateral "
         "guarda_rival cruzado_perfeito estala_ansioso "
         "respira_fundo garra_levantada passo_frente "
         "guarda_baixa garra_escuridao recua_susto "
         "avanca_garra comemora_garra_alta alivio_cruzado "
         "acena_turma").split()

# pose h_* -> (slot 3DS, token FR, ressalva)
SLOT_3DS = {
    "chega_passo": ("darkness_f47", "FR_ANDAR_MEIO", ""),
    "olha_lua": ("darkness_f183", "FR_D_CRUZADO_RESPIRO", ""),
    "bracos_cruzados": ("darkness_f187",
                        "FR_D_CRUZADO_RESPIRO2", ""),
    "estala_dedos": ("darkness_f57", "FR_TAUNT_MEIO", ""),
    "garras_abrem": ("darkness_f184", "FR_D_ABRINDO_MEIO", ""),
    "vira_guarda": ("darkness_f181", "FR_D_GARRAS_BAIXANDO",
                    "guarda em garras baixando"),
    "aponta_garra": ("darkness_f180", "FR_D_AVANCO_SUSTENTADO",
                     "aponta em avanco sustentado"),
    "espera_cruzado": ("darkness_f46", "FR_IDLE_MEIO", ""),
    "cabeca_baixa_pensa": ("darkness_f192",
                           "FR_D_TONTO_BALANCO_MEIO",
                           "cabeca baixa em tonto meio"),
    "garra_peito": ("darkness_f58", "FR_VITORIA_MEIO", ""),
    "olhar_lateral": ("darkness_f193",
                      "FR_D_ROLAMENTO_GIRO_MEIO",
                      "costas parciais em rolamento meio"),
    "guarda_rival": ("darkness_f179", "FR_D_AVANCO_MEIO", ""),
    "cruzado_perfeito": ("darkness_f165", "FR_POUSO_MEIO",
                         "DERIVADO: cruzado em pouso meio"),
    "estala_ansioso": ("darkness_f168", "FR_LEVANTAR_MEIO2",
                       "DERIVADO: estala em levantar meio"),
    "respira_fundo": ("darkness_f159", "FR_CORRER_RETORNO",
                      "DERIVADO: respira em correr retorno"),
    "garra_levantada": ("darkness_f164", "FR_PULAR_PREPARO",
                        "garra alta em pular preparo"),
    "passo_frente": ("darkness_f188",
                     "FR_D_ANDAR_PASSAGEM_MEIO", ""),
    "guarda_baixa": ("darkness_f185", "FR_D_CHAO_ASSENTA", ""),
    "garra_escuridao": ("darkness_f162", "FR_BLOQUEAR_INICIO",
                        "garra estendida em bloquear inicio"),
    "recua_susto": ("darkness_f186", "FR_D_TOMBANDO_MEIO", ""),
    "avanca_garra": ("darkness_f167", "FR_CAIR_TOMBANDO",
                     "DERIVADO: avanco em cair tombando"),
    "comemora_garra_alta": ("darkness_f163",
                            "FR_BLOQUEAR_RETORNO",
                            "DERIVADO: comemora em bloquear "
                            "retorno"),
    "alivio_cruzado": ("darkness_f194",
                       "FR_D_LEVANTAR_IMPULSO_MEIO",
                       "DERIVADO: alivio em levantar impulso"),
    "acena_turma": ("darkness_f190",
                    "FR_D_BLOQUEAR_IMPACTO_MEIO",
                    "DERIVADO: aceno em bloquear impacto; "
                    "mao aberta de aceno"),
}
# pose h_* -> (slot R36S, ressalva); meios/variantes livres
SLOT_R36S = {
    "chega_passo": ("andar15", ""),
    "olha_lua": ("idle15", ""),
    "bracos_cruzados": ("idle25", ""),
    "estala_dedos": ("taunt15", ""),
    "garras_abrem": ("taunt25", ""),
    "vira_guarda": ("virar", ""),
    "aponta_garra": ("taunt25_b", "aponta em taunt variante"),
    "espera_cruzado": ("idle25_c", ""),
    "cabeca_baixa_pensa": ("tonto3_c", "cabeca baixa em tonto"),
    "garra_peito": ("vitoria15", ""),
    "olhar_lateral": ("virar2", "costas parciais"),
    "guarda_rival": ("bloquear15", "guarda em bloquear meio"),
    "cruzado_perfeito": ("bloquear25", "cruzado em bloquear"),
    "estala_ansioso": ("taunt15_c", ""),
    "respira_fundo": ("levantar15", "respira em levantar meio"),
    "garra_levantada": ("taunt25_c", ""),
    "passo_frente": ("andar25", ""),
    "guarda_baixa": ("bloquear15_b", "guarda baixa em bloquear"),
    "garra_escuridao": ("bloquear15_c", "garra em bloquear"),
    "recua_susto": ("hit25", ""),
    "avanca_garra": ("bloquear25_b", "avanco em bloquear var"),
    "comemora_garra_alta": ("vitoria25", ""),
    "alivio_cruzado": ("levantar25", "alivio em levantar meio"),
    "acena_turma": ("bloquear25_c",
                    "aceno em bloquear variante; mao aberta"),
}


def _um(alvos, frac_ref, registros, anteriores, pasta_backup):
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
                           / f"h_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"h_{pose}", "slot": rotulo,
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
                     "triplo2-paridade-2026-12-26.json",
                     "triplo3-darkness-paridade-2026-12-26.json",
                     "triplo4-darkness-paridade-2026-12-26.json"):
        man = base / "tools" / nome_man
        if man.exists():
            ocup |= {k.split("/", 1)[1] for k in
                     json.loads(man.read_text())["slots"]
                     if k.startswith("guigo/")}
    return ocup


def _gravar(caminho, plataforma, registros):
    dados = {"data": "2026-12-26", "plataforma": plataforma,
             "fonte": "Mobile 0.264.0 h_* Darkness historia "
                      "(24 poses de cena)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = (base / "tools"
                 / "historia-darkness-paridade-2026-12-26.json")
    anteriores = _anteriores(manifesto)
    ocupados = _ocupados(base)
    alvos = []
    for pose in POSES:
        rotulo, _tok, ressalva = SLOT_3DS[pose]
        assert rotulo not in ocupados, (pose, rotulo)
        alvos.append((pose, gfx / f"{rotulo}.png", rotulo,
                      ressalva))
    assert len({a[2] for a in alvos}) == 24
    idle = Image.open(gfx / "darkness_var43.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox()
    frac_ref = (bb[3] - bb[1]) / idle.height
    registros = {}
    feitos = _um(alvos, frac_ref, registros, anteriores,
                 BACKUPS / "3ds-slots")
    for pose in POSES:
        registros[f"guigo/{SLOT_3DS[pose][0]}"]["token"] = \
            SLOT_3DS[pose][1]
    _gravar(manifesto, "3ds", registros)
    print(f"historia 3ds darkness: 24 poses mapeadas, "
          f"{feitos} slots regravados")
    for pose in POSES:
        reg = registros[f"guigo/{SLOT_3DS[pose][0]}"]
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
                 / "historia-darkness-paridade-2026-12-26.json")
    anteriores = _anteriores(manifesto)
    ocupados = _ocupados(base)
    destino_dir = base / "gamedata/sprites/guigo/skin1"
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
        reg = registros[f"guigo/{rotulo}"]
        pose_idx = nomes_pose.index(rotulo)
        base_perm = reg.get("permille_base",
                            larg.get((0, pose_idx), 1000))
        reg["permille_base"] = base_perm
        reg["ch"] = 0
        reg["pose_idx"] = pose_idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    _gravar(manifesto, "r36s", registros)
    print(f"historia r36s guigo: 24 poses mapeadas, "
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
        sys.exit("uso: gerar_historia_darkness_paridade_"
                 "2026_12_26.py historia-3ds|historia-r36s")
