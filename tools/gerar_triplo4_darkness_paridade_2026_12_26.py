#!/usr/bin/env python3
"""Triplo 4 do Darkness (k_*, Mobile 0.260.0) -> 3DS/R36S.

Molde: gerar_triplo3_darkness_paridade_2026_12_26.py: as 24
poses k_* do Darkness entram na IMAGEM de um slot variante/meio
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
Manifesto: tools/triplo4-darkness-paridade-2026-12-26.json em
cada repo; reaplicar sem regenerar nao mexe (hash confere).
Uso: gerar_triplo4_darkness_paridade_2026_12_26.py triplo4-3ds|triplo4-r36s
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
           / "triplo4-darkness-2026-12-26/backups")

POSES = ("defender_impacto_alto defender_passo_tras "
         "apanhar_cabeca_tras apanhar_barriga_dobrado "
         "cair_girando_lado levantar_apoio_garra "
         "rekka1_prep_baixa rekka1_recupera "
         "garra_dupla_descendente garra_gancho_curto "
         "especial_prep_agachado super_prep_ajoelhado "
         "idle_respiracao_alta idle_garra_baixando "
         "agachar_descendo agachar_subindo chute_medio_prep "
         "chute_medio_extensao entrada_virada_casaco "
         "vitoria_garra_peito taunt_chama_garras "
         "andar_contato_frente correr_suspensao "
         "pular_descida_garra").split()

# pose k_* -> (arquivo slot 3DS, semantica do slot, ressalva)
# darkness: var 61 + meio 28, 72 ocupados t/x/y, 17 livres + 7 f_*
SLOT_3DS = {
    "defender_impacto_alto": ("darkness_var31", "bloquear_b",
                              "rosto escondido na folha"),
    "defender_passo_tras": ("meio_darkness_10", "idle_b",
                            "sem bloquear livre alem do var31; "
                            "passo de guarda em idle variante"),
    "apanhar_cabeca_tras": ("darkness_f166", "hit_b",
                            "DERIVADO f_* (faltou livre): hit "
                            "variante de transicao"),
    "apanhar_barriga_dobrado": ("meio_darkness_01", "cair15",
                                "sem hit livre; dobrado caindo"),
    "cair_girando_lado": ("meio_darkness_00", "cair_b", ""),
    "levantar_apoio_garra": ("meio_darkness_13", "cair25",
                             "sem levantar livre; cauda do "
                             "cair virando levantar"),
    "rekka1_prep_baixa": ("meio_darkness_11", "taunt_c",
                          "sem soco/garra livre; prep baixa "
                          "em taunt variante"),
    "rekka1_recupera": ("darkness_var24", "idle3_b",
                        "sem soco livre; recuperacao em idle "
                        "variante; garra quase punho"),
    "garra_dupla_descendente": ("meio_darkness_17", "taunt_d",
                                "sem soco livre; garras altas "
                                "em taunt variante"),
    "garra_gancho_curto": ("darkness_var42", "idle2_b",
                           "sem soco livre; gancho curto em "
                           "idle variante"),
    "especial_prep_agachado": ("darkness_f182", "agachar_b",
                               "DERIVADO f_* extra: carga "
                               "agachada; cabelo no rosto"),
    "super_prep_ajoelhado": ("darkness_f189", "agachar2_b",
                             "DERIVADO f_* extra: carga "
                             "ajoelhada; cabelo no rosto"),
    "idle_respiracao_alta": ("darkness_var20", "idle2_c", ""),
    "idle_garra_baixando": ("darkness_var37", "idle2_c", ""),
    "agachar_descendo": ("darkness_f160", "agachar15",
                         "DERIVADO f_* transicao; mao no chao"),
    "agachar_subindo": ("darkness_f161", "agachar25",
                        "DERIVADO f_* transicao"),
    "chute_medio_prep": ("darkness_f49", "chute25",
                         "DERIVADO f_* blend; chute medio, "
                         "nao baixo"),
    "chute_medio_extensao": ("darkness_f38", "chute2",
                             "DERIVADO f_* variante; chute "
                             "medio, nao baixo"),
    "entrada_virada_casaco": ("meio_darkness_21", "idle_c",
                              "sem andar livre; chegada "
                              "parando em idle variante"),
    "vitoria_garra_peito": ("darkness_var47", "idle2_d",
                            "sem vitoria livre; garra no "
                            "peito em idle variante"),
    "taunt_chama_garras": ("meio_darkness_05", "taunt_b", ""),
    "andar_contato_frente": ("darkness_var44", "idle_c",
                             "sem andar livre; contato do "
                             "passo em idle variante"),
    "correr_suspensao": ("meio_darkness_22", "idle2_c",
                         "sem correr livre; suspensao em "
                         "idle variante"),
    "pular_descida_garra": ("darkness_var22", "pular_c", ""),
}
# pose k_* -> (slot R36S, ressalva); variantes _b/_c/_d livres
SLOT_R36S = {
    "defender_impacto_alto": ("bloquear_c",
                              "rosto escondido na folha"),
    "defender_passo_tras": ("bloquear_d", ""),
    "apanhar_cabeca_tras": ("hit2_c", ""),
    "apanhar_barriga_dobrado": ("tonto3_b",
                                "sem hit livre; dobrado em "
                                "tonto variante"),
    "cair_girando_lado": ("cair15_c", ""),
    "levantar_apoio_garra": ("cair25_c",
                             "sem levantar livre; cauda do "
                             "cair virando levantar"),
    "rekka1_prep_baixa": ("esquiva3_b",
                          "sem soco livre; prep baixa em "
                          "esquiva variante"),
    "rekka1_recupera": ("esquiva3_c",
                        "sem soco livre; recuperacao em "
                        "esquiva variante; garra quase punho"),
    "garra_dupla_descendente": ("taunt2_b",
                                "sem soco livre; garras altas "
                                "em taunt variante"),
    "garra_gancho_curto": ("taunt2_c",
                           "sem soco livre; gancho curto em "
                           "taunt variante"),
    "especial_prep_agachado": ("agachar25_c",
                               "carga agachada; cabelo no rosto"),
    "super_prep_ajoelhado": ("agachar_d",
                             "carga ajoelhada; cabelo no rosto"),
    "idle_respiracao_alta": ("idle3_b", ""),
    "idle_garra_baixando": ("idle3_c", ""),
    "agachar_descendo": ("agachar15_b", "mao no chao"),
    "agachar_subindo": ("agachar15_c", ""),
    "chute_medio_prep": ("chute15_c", "chute medio, nao baixo"),
    "chute_medio_extensao": ("chute2_c", "chute medio, nao baixo"),
    "entrada_virada_casaco": ("esquiva2_c",
                              "sem virar livre; virada do "
                              "casaco em esquiva variante"),
    "vitoria_garra_peito": ("vitoria25_b", ""),
    "taunt_chama_garras": ("taunt15_b", ""),
    "andar_contato_frente": ("dash2_c",
                             "sem andar livre; contato do "
                             "passo em dash variante"),
    "correr_suspensao": ("correr15_b", ""),
    "pular_descida_garra": ("pular15_b", ""),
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
                           / f"k_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"k_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.260.0 k_* Darkness (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo4-darkness-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-paridade-2026-12-26.json",
                     "triplo3-darkness-paridade-2026-12-26.json"):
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
    print(f"triplo4 3ds darkness: 24 poses mapeadas, "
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
    manifesto = base / "tools/triplo4-darkness-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-paridade-2026-12-26.json",
                     "triplo3-darkness-paridade-2026-12-26.json"):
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
    print(f"triplo4 r36s guigo: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo4-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo4-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo4_darkness_paridade_2026_12_26.py "
                 "triplo4-3ds|triplo4-r36s")
