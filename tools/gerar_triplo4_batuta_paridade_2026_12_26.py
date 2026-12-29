#!/usr/bin/env python3
"""Triplo 4 do Batuta (q_*, Mobile 0.261.0) -> 3DS/R36S.

Molde: gerar_triplo3_batuta_paridade_2026_12_26.py: as 24 poses
q_* do Batuta entram na IMAGEM de um slot LIVRE da mesma familia
semantica (sem tocar slot das 264 t_*, das x_* nem das z_*
anteriores -- trava contra os tres manifestos), sem token/clip/
tick/caixa/dano/save novo. 3DS Batuta livres antes: 3 var + 7
meio = 10 (conferido nos manifestos t/x/z); faltam 14: entram
em slot DERIVADO f_* da mesma familia (blend/transicao, nenhum
t_*/x_*/z_*), declarado por pose. Livres restantes: 0+0.
R36S rodolpho segue 187 PNG (livres _b/_c/_d de sobra).
Escala pela fracao de conteudo do canvas, pes na base do slot;
pose larga alarga o canvas ate 2,2x sem deformar (R36S: permille
LARG_POSE_LARGA ch=1 multiplicado pelo mesmo fator, emitido no
manifesto + tabela mesclada pra colar no main.c). So o Batuta;
Jhonatan fora. Ressalvas das folhas: taunt palma no peito
vizinha da vitoria; rec aerea vizinha do apanhar aereo; empurrao
palmas fundidas; chute aereo le joelhada; bloquear rosto
escondido. Folha gerada da referencia aprovada: nao e desenho a
mao nem igual ao video (60%/40%), local sem subir.
Manifesto: tools/triplo4-batuta-paridade-2026-12-26.json em
cada repo; reaplicar sem regenerar nao mexe (hash confere).
Uso: gerar_triplo4_batuta_paridade_2026_12_26.py triplo4-3ds|triplo4-r36s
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
           / "triplo4-batuta-2026-12-26/backups")

POSES = ("vitoria_punho_peito esquiva_desvio_tronco "
         "cair_impacto_chao tonto_joelhos_bambos "
         "andartras_guarda_alta_ponta_pe taunt_batendo_peito "
         "entrada_apontando rolamento_ombro_chao "
         "super_disparo_punho chute_pesado_prep_joelho_alto "
         "levantar_giro_guarda rec_aerea_giro empurrao_palmas "
         "chute_aereo_mergulho recuo_guarda_deslizando "
         "derrota_rolando_lado rasteira_varrida_giro "
         "andar_contato_calcanhar_frente apanhar_aereo_arqueado "
         "soco_aereo_subindo punho_especial_carga_baixa "
         "agachar_guarda_baixa bloquear_guarda_fechada "
         "bloquear_agachado_fechado").split()

# pose q_* -> (arquivo slot 3DS, semantica do slot, ressalva)
# batuta livres: 3 var + 7 meio (t_* 24 + x_* 24 + z_* 24 ocupados);
# 14 restantes em f_* derivado da mesma familia (declarado)
SLOT_3DS = {
    "vitoria_punho_peito": ("meio_batuta_18", "vitoria_c", ""),
    "esquiva_desvio_tronco": ("meio_batuta_10", "idle_b",
        "sem esquiva livre; desvio de tronco em idle variante"),
    "cair_impacto_chao": ("batuta_var07", "cair_c", ""),
    "tonto_joelhos_bambos": ("meio_batuta_17", "taunt_d",
        "sem tonto livre; joelhos bambos em taunt variante"),
    "andartras_guarda_alta_ponta_pe": ("meio_batuta_11", "taunt_c",
        "sem andar livre; guarda alta em taunt variante; "
        "aereo na ponta do pe"),
    "taunt_batendo_peito": ("batuta_var38", "taunt_b",
        "palma no peito, vizinha da vitoria"),
    "entrada_apontando": ("meio_batuta_05", "taunt_b",
        "sem entrada livre; apontando em taunt variante; "
        "braco sem tatuagem"),
    "rolamento_ombro_chao": ("meio_batuta_01", "cair15",
        "rolamento no chao em cair variante"),
    "super_disparo_punho": ("batuta_f50", "especial25",
        "DERIVADO f_* (faltou livre): disparo em especial "
        "blend; barba curta de perfil"),
    "chute_pesado_prep_joelho_alto": ("batuta_f49", "chute25",
        "DERIVADO f_* blend: prep joelho alto"),
    "levantar_giro_guarda": ("batuta_f55", "levantar25",
        "DERIVADO f_* blend: giro pra guarda"),
    "rec_aerea_giro": ("batuta_var21", "idle_c",
        "sem pular livre; recuperacao aerea pra idle variante; "
        "vizinha do apanhar aereo"),
    "empurrao_palmas": ("batuta_f48", "soco25",
        "DERIVADO f_* blend: palmas fundidas numa so"),
    "chute_aereo_mergulho": ("batuta_f51", "pular25",
        "DERIVADO f_* blend: mergulho le joelhada"),
    "recuo_guarda_deslizando": ("batuta_f53", "bloquear25",
        "DERIVADO f_* blend: recuo em guarda"),
    "derrota_rolando_lado": ("meio_batuta_14", "cair_c", ""),
    "rasteira_varrida_giro": ("batuta_f56", "agachar25",
        "DERIVADO f_* blend: varrida baixa com giro"),
    "andar_contato_calcanhar_frente": ("batuta_f47", "andar25",
        "DERIVADO f_* blend: contato do passo; calcanhar "
        "pouco marcado"),
    "apanhar_aereo_arqueado": ("batuta_f52", "hit25",
        "DERIVADO f_* blend: apanhar arqueado"),
    "soco_aereo_subindo": ("batuta_f36", "pular_b",
        "DERIVADO f_* variante: soco subindo em pular "
        "variante; braco tatuado embaixo"),
    "punho_especial_carga_baixa": ("batuta_f18", "especial2",
        "DERIVADO f_* prep: carga baixa"),
    "agachar_guarda_baixa": ("batuta_f42", "agachar2",
        "DERIVADO f_* variante: guarda baixa agachado"),
    "bloquear_guarda_fechada": ("batuta_f41", "bloquear2",
        "DERIVADO f_* variante: rosto escondido"),
    "bloquear_agachado_fechado": ("batuta_f162", "bloquear15",
        "DERIVADO f_* transicao: rosto escondido"),
}
SLOT_R36S = {
    "vitoria_punho_peito": ("vitoria25_b", ""),
    "esquiva_desvio_tronco": ("esquiva3_b", ""),
    "cair_impacto_chao": ("cair15_c", ""),
    "tonto_joelhos_bambos": ("tonto3_b", ""),
    "andartras_guarda_alta_ponta_pe": ("dash4_b",
        "sem andar livre; passo pra tras em dash variante; "
        "aereo na ponta do pe"),
    "taunt_batendo_peito": ("taunt15_b",
        "palma no peito, vizinha da vitoria"),
    "entrada_apontando": ("taunt15_c",
        "sem entrada livre; apontando em taunt variante; "
        "braco sem tatuagem"),
    "rolamento_ombro_chao": ("esquiva3_c",
        "rolamento no chao em esquiva variante"),
    "super_disparo_punho": ("idle25_c",
        "sem especial/super livre; disparo em idle variante; "
        "barba curta de perfil"),
    "chute_pesado_prep_joelho_alto": ("chute15_c", ""),
    "levantar_giro_guarda": ("cair2_c",
        "sem levantar livre; cauda do cair virando guarda"),
    "rec_aerea_giro": ("correr2_b",
        "sem pular livre; recuperacao aerea em correr "
        "variante; vizinha do apanhar aereo"),
    "empurrao_palmas": ("dash4_c",
        "sem especial livre; empurrao avancando em dash "
        "variante; palmas fundidas"),
    "chute_aereo_mergulho": ("chute2_c",
        "mergulho le joelhada descendente"),
    "recuo_guarda_deslizando": ("bloquear15_c", ""),
    "derrota_rolando_lado": ("cair25_c", ""),
    "rasteira_varrida_giro": ("agachar15_b",
        "varrida baixa em agachar variante"),
    "andar_contato_calcanhar_frente": ("correr25_b",
        "sem andar livre; contato do passo em correr "
        "variante; calcanhar pouco marcado"),
    "apanhar_aereo_arqueado": ("hit2_c", ""),
    "soco_aereo_subindo": ("pular2_c",
        "sem soco livre; soco subindo em pular variante; "
        "braco tatuado embaixo"),
    "punho_especial_carga_baixa": ("agachar25_b",
        "sem especial livre; carga baixa agachada"),
    "agachar_guarda_baixa": ("agachar_d", ""),
    "bloquear_guarda_fechada": ("bloquear_d",
        "rosto escondido atras dos antebracos"),
    "bloquear_agachado_fechado": ("bloquear2_c",
        "rosto escondido atras dos antebracos"),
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
                           / f"q_{pose}.png").convert("RGBA")
        fonte = par.limpar_fragmentos(fonte)
        fonte = fonte.crop(fonte.getchannel("A").getbbox())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = par._encaixar_triplo(fonte, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"q_{pose}", "slot": rotulo,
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
             "fonte": "Mobile 0.261.0 q_* Batuta (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo4-batuta-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot z pode ser slot t_*/x_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-batuta-paridade-2026-12-26.json",
                     "triplo3-batuta-paridade-2026-12-26.json"):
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
    print(f"triplo4 3ds batuta: 24 poses mapeadas, "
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
    manifesto = base / "tools/triplo4-batuta-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-batuta-paridade-2026-12-26.json",
                     "triplo3-batuta-paridade-2026-12-26.json"):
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
    print(f"triplo4 r36s rodolpho: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo4-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo4-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo4_batuta_paridade_2026_12_26.py "
                 "triplo4-3ds|triplo4-r36s")
