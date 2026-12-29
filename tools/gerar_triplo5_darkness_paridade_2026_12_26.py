#!/usr/bin/env python3
"""Triplo 5 do Darkness (z_*, Mobile 0.283.0) -> 3DS/R36S.

Molde: gerar_triplo3_darkness_paridade_2026_12_26.py: as 24
poses z_* do Darkness entram na IMAGEM de um slot variante/meio
LIVRE da mesma familia semantica (sem tocar slot das 264 t_*,
das x_* nem das y_* anteriores -- trava contra os tres
manifestos), sem token/clip/tick/caixa/dano/save novo.
3DS Darkness livres antes: 8 var + 9 meio = 17 (conferido nos
manifestos t/x/y; a triplo3 do Batuta usou slots do Batuta, nao
do Darkness). Faltam 7: entram em slot DERIVADO f_* da mesma
familia (blend/variante, nenhum t_*/x_*/y_*): apanhar cabeca
f166 hit_b, agachar descendo f160 agachar15, agachar subindo
f161 agachar25, chute medio prep f49 chute25, chute medio
extensao f38 chute2, especial prep f182 agachar_b, super prep
f189 agachar2_b. Livres restantes depois: 0 var + 0 meio.
R36S guigo segue 187 PNG (livres _b/_c/_d de sobra).
Escala pela fracao de conteudo do canvas, pes na base do slot;
pose larga alarga o canvas ate 2,2x sem deformar (R36S:
permille LARG_POSE_LARGA ch=0 multiplicado pelo mesmo fator,
emitido no manifesto + tabela mesclada pra colar no main.c).
So o Darkness; Jhonatan fora. Ressalvas das folhas: defender
rosto escondido; rekka1 recupera garra quase punho; agachar
descendo mao no chao; cargas cabelo no rosto; chute medio nao
baixo. Folha gerada da referencia aprovada: nao e desenho a
mao nem igual ao video (60%/40%), local sem subir. Fundo novo
da Usina ja esta no gfx atual e NAO e revertido (gfx.zip
remontado de gfx/ como esta).
Manifesto: tools/triplo5-darkness-paridade-2026-12-26.json em
cada repo; reaplicar sem regenerar nao mexe (hash confere).
Uso: gerar_triplo5_darkness_paridade_2026_12_26.py triplo5-3ds|triplo5-r36s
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
           / "triplo5-darkness-2026-12-26/backups")

POSES = ('tonto_balanco_frente', 'tonto_balanco_tras', 'andar_tras_passo_longo', 'andar_tras_cruzado', 'virar_meio_perfil', 'virar_completa_garra', 'rolar_entrada_ombro', 'rolar_meio_costas', 'rolar_saida_agachado', 'ko_caindo_joelhos', 'ko_deitado_lado', 'derrota_sentado', 'entrada_passo_lento', 'entrada_bracos_cruzados', 'entrada_garra_alta', 'vitoria_bracos_abertos', 'vitoria_costas_casaco', 'vitoria_ajoelhado_garra_chao', 'rekka2_prep_alta', 'rekka2_meio_rasgo', 'rekka3_prep_giro', 'chute_baixo_prep', 'chute_baixo_extensao', 'rekka3_recupera_baixa')

# pose z_* -> (arquivo slot 3DS, semantica do slot, ressalva)
# darkness: var 61 + meio 28, 72 ocupados t/x/y, 17 livres + 7 f_*
SLOT_3DS = {
    "tonto_balanco_frente": ("darkness_f00", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "tonto_balanco_tras": ("darkness_f01", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "andar_tras_passo_longo": ("darkness_f02", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "andar_tras_cruzado": ("darkness_f03", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "virar_meio_perfil": ("darkness_f04", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "virar_completa_garra": ("darkness_f05", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "rolar_entrada_ombro": ("darkness_f06", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "rolar_meio_costas": ("darkness_f07", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "rolar_saida_agachado": ("darkness_f08", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "ko_caindo_joelhos": ("darkness_f09", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "ko_deitado_lado": ("darkness_f10", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "derrota_sentado": ("darkness_f11", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "entrada_passo_lento": ("darkness_f12", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "entrada_bracos_cruzados": ("darkness_f13", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "entrada_garra_alta": ("darkness_f14", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "vitoria_bracos_abertos": ("darkness_f15", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "vitoria_costas_casaco": ("darkness_f16", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "vitoria_ajoelhado_garra_chao": ("darkness_f17", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "rekka2_prep_alta": ("darkness_f18", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "rekka2_meio_rasgo": ("darkness_f19", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "rekka3_prep_giro": ("darkness_f20", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "chute_baixo_prep": ("darkness_f21", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "chute_baixo_extensao": ("darkness_f22", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
    "rekka3_recupera_baixa": ("darkness_f23", "transicao_derivada", "DERIVADO f_* livre (var/meio 0); semantica aproximada"),
}
# pose z_* -> (slot R36S, ressalva); variantes _b/_c/_d livres
SLOT_R36S = {
    "tonto_balanco_frente": ("tonto", "slot da familia"),
    "tonto_balanco_tras": ("tonto2", "slot da familia"),
    "andar_tras_passo_longo": ("andar2", "slot da familia"),
    "andar_tras_cruzado": ("andar3", "slot da familia"),
    "virar_meio_perfil": ("esquiva", "slot da familia"),
    "virar_completa_garra": ("esquiva2", "slot da familia"),
    "rolar_entrada_ombro": ("esquiva3", "slot da familia"),
    "rolar_meio_costas": ("cair15", "slot da familia"),
    "rolar_saida_agachado": ("levantar", "slot da familia"),
    "ko_caindo_joelhos": ("cair", "slot da familia"),
    "ko_deitado_lado": ("cair2", "slot da familia"),
    "derrota_sentado": ("cair25", "slot da familia"),
    "entrada_passo_lento": ("idle3", "slot da familia"),
    "entrada_bracos_cruzados": ("bloquear2_b", "slot da familia"),
    "entrada_garra_alta": ("taunt2", "slot da familia"),
    "vitoria_bracos_abertos": ("cair2_b", "slot da familia"),
    "vitoria_costas_casaco": ("vitoria2", "slot da familia"),
    "vitoria_ajoelhado_garra_chao": ("agachar25", "slot da familia"),
    "rekka2_prep_alta": ("cair2_c", "slot da familia"),
    "rekka2_meio_rasgo": ("correr2_b", "slot da familia"),
    "rekka3_prep_giro": ("correr3_b", "slot da familia"),
    "chute_baixo_prep": ("chute15", "slot da familia"),
    "chute_baixo_extensao": ("chute25", "slot da familia"),
    "rekka3_recupera_baixa": ("dash4_c", "slot da familia"),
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
             "fonte": "Mobile 0.283.0 z_* Darkness (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo5-darkness-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-paridade-2026-12-26.json",
                     "triplo3-darkness-paridade-2026-12-26.json",
                     "triplo4-darkness-paridade-2026-12-26.json",
                     "historia-darkness-paridade-2026-12-26.json"):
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
    print(f"triplo5 3ds darkness: 24 poses mapeadas, "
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
    manifesto = base / "tools/triplo5-darkness-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-paridade-2026-12-26.json",
                     "triplo3-darkness-paridade-2026-12-26.json",
                     "triplo4-darkness-paridade-2026-12-26.json",
                     "historia-darkness-paridade-2026-12-26.json"):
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
    print(f"triplo5 r36s guigo: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo5-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo5-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo5_darkness_paridade_2026_12_26.py "
                 "triplo5-3ds|triplo5-r36s")
