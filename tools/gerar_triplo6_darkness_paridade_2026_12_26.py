#!/usr/bin/env python3
"""Triplo 6 do Darkness (q_*, Mobile 0.303.0) -> 3DS/R36S.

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
Manifesto: tools/triplo6-darkness-paridade-2026-12-26.json em
cada repo; reaplicar sem regenerar nao mexe (hash confere).
Uso: gerar_triplo6_darkness_paridade_2026_12_26.py triplo6-3ds|triplo6-r36s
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
           / "triplo6-darkness-2026-12-26/backups")

POSES = ('bloquear_garras_cruzadas', 'bloquear_agachado_garras', 'agachar_descendo_garra_chao', 'impacto_guarda_recua', 'impacto_guarda_agachado_recua', 'apanhar_cabeca_tras', 'apanhar_aereo_arqueado', 'esquiva_deslize_baixo', 'rec_aerea_giro', 'dash_tras_passo', 'pouso_agachado_garra_chao', 'pouso_joelhos_dobrados', 'entrar_guarda_passo', 'sair_guarda_relaxa', 'entrar_guarda_agachado', 'sair_guarda_agachado_sobe', 'subir_agachado_pe', 'descer_pe_agachado', 'pre_pulo_enrolado', 'idle_respira_garras', 'garra_baixa_prep', 'rasteira_garra_chao', 'garra_recuo_passo', 'especial_prep_garras')

# pose z_* -> (arquivo slot 3DS, semantica do slot, ressalva)
# darkness: var 61 + meio 28, 72 ocupados t/x/y, 17 livres + 7 f_*
SLOT_3DS = {
    "bloquear_garras_cruzadas": ("darkness_f24", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "bloquear_agachado_garras": ("darkness_f25", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "agachar_descendo_garra_chao": ("darkness_f26", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "impacto_guarda_recua": ("darkness_f27", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "impacto_guarda_agachado_recua": ("darkness_f28", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "apanhar_cabeca_tras": ("darkness_f29", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "apanhar_aereo_arqueado": ("darkness_f30", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "esquiva_deslize_baixo": ("darkness_f31", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "rec_aerea_giro": ("darkness_f32", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "dash_tras_passo": ("darkness_f33", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "pouso_agachado_garra_chao": ("darkness_f34", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "pouso_joelhos_dobrados": ("darkness_f35", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "entrar_guarda_passo": ("darkness_f36", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "sair_guarda_relaxa": ("darkness_f37", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "entrar_guarda_agachado": ("darkness_f39", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "sair_guarda_agachado_sobe": ("darkness_f40", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "subir_agachado_pe": ("darkness_f41", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "descer_pe_agachado": ("darkness_f42", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "pre_pulo_enrolado": ("darkness_f43", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "idle_respira_garras": ("darkness_f44", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "garra_baixa_prep": ("darkness_f45", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "rasteira_garra_chao": ("darkness_f48", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "garra_recuo_passo": ("darkness_f50", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
    "especial_prep_garras": ("darkness_f51", "transicao_derivada", "DERIVADO f_* livre; semantica aproximada"),
}
# pose z_* -> (slot R36S, ressalva); variantes _b/_c/_d livres
SLOT_R36S = {
    "bloquear_garras_cruzadas": ("bloquear", "slot livre da familia/base semantica"),
    "bloquear_agachado_garras": ("bloquear2", "slot livre da familia/base semantica"),
    "agachar_descendo_garra_chao": ("agachar", "slot livre da familia/base semantica"),
    "impacto_guarda_recua": ("bloquear_e", "slot livre da familia/base semantica"),
    "impacto_guarda_agachado_recua": ("dash4", "slot livre da familia/base semantica"),
    "apanhar_cabeca_tras": ("hit", "slot livre da familia/base semantica"),
    "apanhar_aereo_arqueado": ("hit2", "slot livre da familia/base semantica"),
    "esquiva_deslize_baixo": ("dash", "slot livre da familia/base semantica"),
    "rec_aerea_giro": ("pular2_c", "slot livre da familia/base semantica"),
    "dash_tras_passo": ("dash2", "slot livre da familia/base semantica"),
    "pouso_agachado_garra_chao": ("agachar15", "slot livre da familia/base semantica"),
    "pouso_joelhos_dobrados": ("agachar2", "slot livre da familia/base semantica"),
    "entrar_guarda_passo": ("andar", "slot livre da familia/base semantica"),
    "sair_guarda_relaxa": ("idle2", "slot livre da familia/base semantica"),
    "entrar_guarda_agachado": ("chute2", "slot livre da familia/base semantica"),
    "sair_guarda_agachado_sobe": ("correr15", "slot livre da familia/base semantica"),
    "subir_agachado_pe": ("correr2", "slot livre da familia/base semantica"),
    "descer_pe_agachado": ("correr25", "slot livre da familia/base semantica"),
    "pre_pulo_enrolado": ("pular15", "slot livre da familia/base semantica"),
    "idle_respira_garras": ("correr_e", "slot livre da familia/base semantica"),
    "garra_baixa_prep": ("agachar_e", "slot livre da familia/base semantica"),
    "rasteira_garra_chao": ("chute3", "slot livre da familia/base semantica"),
    "garra_recuo_passo": ("dash3", "slot livre da familia/base semantica"),
    "especial_prep_garras": ("especial15", "slot livre da familia/base semantica"),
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
             "fonte": "Mobile 0.303.0 q_* Darkness (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24,
             "total": len(registros), "slots": registros}
    caminho.write_text(json.dumps(dados, ensure_ascii=False,
                                  indent=1, sort_keys=True) + "\n")


def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"
    gfx = base / "gfx"
    manifesto = base / "tools/triplo6-darkness-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    # trava: nenhum slot x pode ser slot t_* ja ocupado
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-paridade-2026-12-26.json",
                     "triplo3-darkness-paridade-2026-12-26.json",
                     "triplo4-darkness-paridade-2026-12-26.json",
                     "historia-darkness-paridade-2026-12-26.json",
                     "triplo5-darkness-paridade-2026-12-26.json"):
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
    print(f"triplo6 3ds darkness: 24 poses mapeadas, "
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
    manifesto = base / "tools/triplo6-darkness-paridade-2026-12-26.json"
    anteriores = _anteriores(manifesto)
    t_ocupados = set()
    for nome_man in ("triplo-paridade-2026-12-25.json",
                     "triplo2-paridade-2026-12-26.json",
                     "triplo3-darkness-paridade-2026-12-26.json",
                     "triplo4-darkness-paridade-2026-12-26.json",
                     "historia-darkness-paridade-2026-12-26.json",
                     "triplo5-darkness-paridade-2026-12-26.json"):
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
    print(f"triplo6 r36s guigo: 24 poses mapeadas, "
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
    if sys.argv[1:] == ["triplo6-3ds"]:
        aplicar_3ds()
    elif sys.argv[1:] == ["triplo6-r36s"]:
        aplicar_r36s()
    else:
        sys.exit("uso: gerar_triplo6_darkness_paridade_2026_12_26.py "
                 "triplo6-3ds|triplo6-r36s")
