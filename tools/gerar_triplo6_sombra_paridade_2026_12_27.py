#!/usr/bin/env python3
"""Triplo6 Sombra so6_* Mobile 0.320.0 -> 3DS/R36S.
3DS: atlas extra_sombra2 (24 poses, frames 370-393, rgba5551,
so par solo/selecao igual extra_sombra, fallback equivalente,
token trocado em quadro sem hitbox do clip semantico).
R36S: slot variante livre (sombra segue 187 PNG, ch=11).
Ticks/caixas intactos, levas anteriores intactas. 60%/40%,
local sem subir. Uso: triplo6-3ds|triplo6-r36s"""
import hashlib, importlib.util, json, re, sys, zipfile
from collections import Counter
from pathlib import Path
from PIL import Image

AQUI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "paridade", AQUI / "gerar_paridade_video_2026_12_25.py")
par = importlib.util.module_from_spec(spec); spec.loader.exec_module(par)
RAIZ = Path.home() / "workspace"
MOB = RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets/sprites/sombra/skin1"
BACKUPS = RAIZ / "jogo-luta-3ds/mobile/tools/triplo6-sombra-2026-12-27/backups"

# (pose, clip 3DS, slot R36S)
POSES = [
 ("bloquear_agachado_manto","CLIP_BLOQUEAR_AGACH_TICK_Q","agachar2"),
 ("impacto_guarda_agachado_recuo","CLIP_BLOQUEAR_AGACHADO_Q","tonto3"),
 ("virar_agachado_manto","CLIP_VIRAR_AGACHADO_Q","andar2"),
 ("pouso_agachado_manto","CLIP_POUSO_Q","vitoria2"),
 ("entrar_guarda_garras","CLIP_BLOQUEAR_TICK_Q","idle2"),
 ("sair_guarda_recuo","CLIP_IDLE_Q","andar3"),
 ("subir_manto_levantando","CLIP_AGACHAR_Q","chute2"),
 ("descer_manto_agachando","CLIP_AGACHAR_Q","chute15"),
 ("dash_frente_manto","CLIP_DASH_FRENTE_Q","dash2"),
 ("pre_pulo_agachado","CLIP_PULAR_Q","pular2"),
 ("andar_inicio_passo","CLIP_ANDAR_Q","correr2"),
 ("andar_fim_passo","CLIP_ANDAR_Q","correr3"),
 ("virar_defesa_manto","CLIP_VIRAR_Q","taunt2"),
 ("descer_defesa_agachado","CLIP_BLOQUEAR_AGACHADO_Q","especial2"),
 ("subir_defesa_garras","CLIP_BLOQUEAR_Q","soco2"),
 ("entrar_guarda_agachado","CLIP_BLOQUEAR_AGACH_TICK_Q","soco15"),
 ("sair_guarda_agachado","CLIP_AGACHAR_Q","correr15"),
 ("pouso_andar_passo","CLIP_POUSO_Q","correr25"),
 ("pouso_corrida_passo","CLIP_SKID_Q","correr_e"),
 ("corrida_inicio_passada","CLIP_CORRER_Q","chute25"),
 ("corrida_inicio_parado","CLIP_CORRER_Q","taunt2_c"),
 ("sair_guarda_passo_lateral","CLIP_ANDAR_Q","especial15"),
 ("virar_corrida_manto","CLIP_VIRAR_CORRER_Q","chute3"),
 ("tonto_capuz_caido","CLIP_TONTO_Q","tonto2"),
]

def encaixar(pose, molde, frac_ref):
    fonte = Image.open(MOB / f"so6_{pose}.png").convert("RGBA")
    fonte = par.limpar_fragmentos(fonte)
    fonte = fonte.crop(fonte.getchannel("A").getbbox())
    return par._encaixar_triplo(fonte, molde, frac_ref)

def escolher(entradas, usados, frac):
    cont = Counter(t for t, _, _ in entradas); n = len(entradas); cand = []
    for i, (tok, sem_hit, _s) in enumerate(entradas):
        if i in usados or not sem_hit or i == 0 or i == n - 1: continue
        if tok.startswith("FR_X"): continue
        score = (4 if cont[tok] > 1 else 0)
        if tok.startswith(("FR_VAR", "FR_MEIO")) or "_MEIO" in tok: score += 3
        if tok in ("FR_IDLE", "FR_GUARDA1", "FR_GUARDA2", "FR_GUARDA3"): score += 1
        score -= abs(i / max(1, n - 1) - frac) * 2
        cand.append((score, i))
    return max(cand)[1] if cand else None

def aplicar_3ds():
    base = RAIZ / "jogo-luta-3ds/3ds"; gfx = base / "gfx"
    main_p = base / "source/main.c"; src = main_p.read_text()
    manifesto_p = base / "tools/triplo6-sombra-paridade-2026-12-27.json"
    if "TRIPLO6_SOMBRA_2026_12_27" in src and manifesto_p.exists():
        print("3ds: triplo6 sombra ja aplicado (idempotente)"); return
    enum = {n: int(v) for n, v in re.findall(r"\b(FR_[A-Z_0-9]+)=(\d+)", src)}
    idle = Image.open(gfx / "meio_sombra_10.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox(); frac_ref = (bb[3] - bb[1]) / idle.height
    molde = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    molde.putpixel((0, 103), (0, 0, 0, 255))
    linhas = ["--atlas -f rgba5551 -z auto"]; registros = []
    for i, (pose, clip, _slot) in enumerate(POSES):
        tela, fator = encaixar(pose, molde, frac_ref)
        arq = f"extra_sombra2_{i:02d}.png"; tela.save(gfx / arq, optimize=True)
        linhas.append(arq)
        registros.append({"pose": f"so6_{pose}", "frame": 370 + i,
                          "arquivo": arq, "canvas": list(tela.size),
                          "fator_largura": round(fator, 4), "clip": clip})
    (gfx / "extra_sombra2.t3s").write_text("\n".join(linhas) + "\n")
    usados = {}; eq = []
    for i, (pose, clip, _slot) in enumerate(POSES):
        m = re.search(r"(static const ClipQuadro " + clip + r"\[(\d+)\]=\{)(.*?)(\};)", src, re.S)
        assert m, clip
        corpo = m.group(3); entradas = []
        for cm in re.finditer(r"CQ\(([A-Z_0-9]+),([^)]*)\)", corpo):
            args = cm.group(2).split(",")
            sem_hit = [a.strip() for a in args[-4:]] == ["0"] * 4
            entradas.append((cm.group(1), sem_hit, cm.span()))
        idx = escolher(entradas, usados.setdefault(clip, set()), (i % 5 + 1) / 6.0)
        assert idx is not None, (pose, clip)
        usados[clip].add(idx)
        tok, _sh, (a, b) = entradas[idx]; novo = f"FR_XS2_{i:02d}"
        trecho = corpo[a:b]
        corpo2 = corpo[:a] + trecho.replace(tok, novo, 1) + corpo[b:]
        src = src[:m.start(3)] + corpo2 + src[m.end(3):]
        eq.append(enum.get(tok, 0))
        registros[i].update({"quadro": idx, "token_antes": tok,
                             "token": novo, "equivalente": enum.get(tok, 0)})
    def troca(velho, novo, qtd=1):
        nonlocal src
        assert velho in src, velho[:90]
        src = src.replace(velho, novo, qtd)
    troca('#include "extra_sombra_t3x.h"',
          '#include "extra_sombra_t3x.h"\n#include "extra_sombra2_t3x.h" /* TRIPLO6_SOMBRA_2026_12_27 */')
    defs = "\n".join(f"#define FR_XS2_{i:02d} {370 + i}" for i in range(24))
    troca('#define VERSAO_JOGO "0.296.0"',
          "/* TRIPLO6_SOMBRA_2026_12_27 frames extra_sombra2 370-393 */\n" + defs +
          '\n#define VERSAO_JOGO "0.297.0" /* TRIPLO6_SOMBRA_2026_12_27: '
          'atlas extra_sombra2 24 poses so6_* Mobile 0.320.0 so no par '
          'solo/selecao, fallback equivalente, ticks/caixas intactos, '
          'Sombra 168->192; Jhonatan fora; local sem subir, nao pronto */ /* 0.296.0')
    troca("if(frame<0)frame=0;if(frame>369)frame=369; /* ATLAS_EXTRA_2026_12_27 */",
          "if(frame<0)frame=0;if(frame>393)frame=393; /* TRIPLO6_SOMBRA_2026_12_27 */")
    m = re.search(r"static const short EXTRA_EQ\[64\]=\{([^}]*)\};", src); assert m
    troca(m.group(0), "static const short EXTRA_EQ[88]={" + m.group(1) + "," +
          ",".join(str(v) for v in eq) + "};")
    troca("C2D_SpriteSheet sh=frame<311?extraDarkness:\n   frame<339?extraBatuta:extraSombra;",
          "C2D_SpriteSheet sh=frame<311?extraDarkness:\n   frame<339?extraBatuta:frame<370?extraSombra:extraSombra2;")
    troca("int idx=frame<311?frame-306:frame<339?frame-311:frame-339;",
          "int idx=frame<311?frame-306:frame<339?frame-311:frame<370?frame-339:frame-370;")
    troca("int nn=frame<311?5:frame<339?28:31;",
          "int nn=frame<311?5:frame<339?28:frame<370?31:24;")
    troca("static C2D_SpriteSheet extraDarkness,extraBatuta,extraSombra; /* ATLAS_EXTRA_2026_12_27 */",
          "static C2D_SpriteSheet extraDarkness,extraBatuta,extraSombra,extraSombra2; /* TRIPLO6_SOMBRA_2026_12_27 */")
    troca(" else if(!quer&&extraSombra){\n  C2D_SpriteSheetFree(extraSombra);extraSombra=NULL;}}",
          " else if(!quer&&extraSombra){\n  C2D_SpriteSheetFree(extraSombra);extraSombra=NULL;}\n"
          " if(quer&&sombra&&!extraSombra2)\n"
          "  extraSombra2=carregarAtlas(extra_sombra2_t3x,\n   extra_sombra2_t3x_size);\n"
          " else if(!quer&&extraSombra2){\n"
          "  C2D_SpriteSheetFree(extraSombra2);extraSombra2=NULL;}}")
    troca("pose>369)return; /* ATLAS_EXTRA_2026_12_27 */",
          "pose>393)return; /* TRIPLO6_SOMBRA_2026_12_27 */")
    troca("if(frame>=339){ /* ATLAS_EXTRA_2026_12_27 */\n  sheetS=extraSombra;idxS=frame-339;nS=31;",
          "if(frame>=370){ /* TRIPLO6_SOMBRA_2026_12_27 */\n  sheetS=extraSombra2;idxS=frame-370;nS=24;\n"
          "  if(!imgAtlasOk(sheetS,idxS,nS))\n"
          "   return desenharSombraSpriteInt(FR_SD_GUARDA,cx,pes,\n"
          "    altura,virado,escX,escY,inclinacao,flash,alfa,contorno);}\n"
          " if(frame>=339){ /* ATLAS_EXTRA_2026_12_27 */\n  sheetS=extraSombra;idxS=frame-339;nS=31;")
    main_p.write_text(src)
    entradas = sorted(p for p in gfx.iterdir() if p.is_file())
    with zipfile.ZipFile(base / "gfx.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for p in entradas: z.write(p, f"gfx/{p.name}")
    dados = (base / "gfx.zip").read_bytes(); metade = len(dados) // 2
    (base / "tools/gfx.zip.parte1").write_bytes(dados[:metade])
    (base / "tools/gfx.zip.parte2").write_bytes(dados[metade:])
    sha = hashlib.sha256(dados).hexdigest()
    rem = base / "tools/remontar_gfx.py"; r = rem.read_text()
    r = re.sub(r"TAMANHO_ESPERADO = \d+", f"TAMANHO_ESPERADO = {len(dados)}", r)
    r = re.sub(r'SHA256_ESPERADO = "[0-9a-f]+"', f'SHA256_ESPERADO = "{sha}"', r)
    r = re.sub(r"ENTRADAS_ESPERADAS = \d+", f"ENTRADAS_ESPERADAS = {len(entradas)}", r)
    rem.write_text(r)
    man = {"data": "2026-12-27", "plataforma": "3ds", "total": 24,
           "gfx_entradas": len(entradas), "gfx_bytes": len(dados),
           "gfx_sha256": sha, "poses": registros}
    manifesto_p.write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n")
    print(f"3ds triplo6 sombra: 24/24 extra_sombra2, gfx.zip {len(entradas)} entradas/{len(dados)} bytes sha256 {sha[:12]}")
    for r_ in registros: print(" ", r_["pose"], r_["clip"], r_["quadro"], r_["token_antes"], "->", r_["token"])

def aplicar_r36s():
    base = RAIZ / "r36s-ports/aquela-galera"
    manifesto_p = base / "tools/triplo6-sombra-paridade-2026-12-27.json"
    anteriores = json.loads(manifesto_p.read_text()).get("slots", {}) if manifesto_p.exists() else {}
    destino_dir = base / "gamedata/sprites/sombra/skin1"
    idle = Image.open(destino_dir / "idle.png").convert("RGBA")
    bb = idle.getchannel("A").getbbox(); frac_ref = (bb[3] - bb[1]) / idle.height
    main_c = (base / "src/main.c").read_text()
    bloco = re.search(r"LARG_POSE_LARGA\[\]\[3\] = \{(.*?)\};", main_c, re.S).group(1)
    larg = {(int(a), int(b)): int(c) for a, b, c in re.findall(r"\{(\d+),(\d+),(\d+)\}", bloco)}
    nomes = re.findall(r'"([a-z0-9_]+)"', re.search(r"POSE_NAME\[NPOSE\] = \{(.*?)\};", main_c, re.S).group(1))
    registros = {}; feitos = 0
    (BACKUPS / "r36s-slots").mkdir(parents=True, exist_ok=True)
    for pose, _clip, slot in POSES:
        destino = destino_dir / f"{slot}.png"; chave = f"sombra/{slot}"
        atual = hashlib.md5(destino.read_bytes()).hexdigest()
        antes_reg = anteriores.get(chave)
        if antes_reg and antes_reg.get("depois") == atual:
            registros[chave] = antes_reg; continue
        copia = BACKUPS / "r36s-slots" / destino.name
        if not copia.exists(): copia.write_bytes(destino.read_bytes())
        antigo = Image.open(destino).convert("RGBA")
        tela, fator = encaixar(pose, antigo, frac_ref)
        tela.save(destino, optimize=True)
        reg = {"pose": f"so6_{pose}", "slot": slot, "arquivo": destino.name,
               "ressalva": "slot variante livre; semantica aproximada",
               "canvas_antes": list(antigo.size), "canvas_depois": list(tela.size),
               "fator_largura": round(fator, 4),
               "antes": (antes_reg or {}).get("antes", atual),
               "depois": hashlib.md5(destino.read_bytes()).hexdigest()}
        if antes_reg and "permille_base" in antes_reg: reg["permille_base"] = antes_reg["permille_base"]
        registros[chave] = reg; feitos += 1
    for pose, _clip, slot in POSES:
        reg = registros[f"sombra/{slot}"]; idx = nomes.index(slot)
        base_perm = reg.get("permille_base", larg.get((11, idx), 1000))
        reg["permille_base"] = base_perm; reg["ch"] = 11; reg["pose_idx"] = idx
        reg["permille"] = round(base_perm * reg["fator_largura"])
    dados = {"data": "2026-12-27", "plataforma": "r36s",
             "fonte": "Mobile 0.320.0 so6_* Sombra (24 poses)",
             "lutadores": 1, "poses_por_lutador": 24, "total": len(registros),
             "slots": registros}
    manifesto_p.write_text(json.dumps(dados, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
    print(f"r36s triplo6 sombra: 24 poses mapeadas, {feitos} slots regravados")
    for pose, _clip, slot in POSES:
        reg = registros[f"sombra/{slot}"]
        print(" ", reg["pose"], "->", slot, reg["canvas_antes"], "->", reg["canvas_depois"],
              "fator", reg["fator_largura"], "permille", reg["permille_base"], "->", reg["permille"])
    if feitos:
        partes = sorted((base / "tools").glob("sprites-sombra-parte*.zip"))
        arquivos = sorted(destino_dir.glob("*.png")); n = len(partes)
        grupos, atual_g, tam = [], [], 0
        limite = sum(p.stat().st_size for p in arquivos) / n * 1.15
        for p in arquivos:
            atual_g.append(p); tam += p.stat().st_size
            if tam >= limite and len(grupos) < n - 1:
                grupos.append(atual_g); atual_g, tam = [], 0
        grupos.append(atual_g)
        for parte, grupo in zip(partes, grupos):
            with zipfile.ZipFile(parte, "w", zipfile.ZIP_DEFLATED) as z:
                for p in grupo: z.write(p, f"gamedata/sprites/sombra/skin1/{p.name}")
            print(f"  {parte.name}: {len(grupo)} png, {parte.stat().st_size} bytes")
    mesclada = dict(larg)
    for reg in registros.values():
        if reg["permille"] > 1000: mesclada[(11, reg["pose_idx"])] = reg["permille"]
    entradas = sorted((a, b, c) for (a, b), c in mesclada.items())
    print(f"LARG_POSE_LARGA mesclada: {len(entradas)} entradas (antes {len(larg)})")
    linhas = ["  " + " ".join("{%d,%d,%d}," % e for e in entradas[i:i+6])
              for i in range(0, len(entradas), 6)]
    saida = BACKUPS.parent / "larg-pose-larga-mesclada.txt"
    saida.write_text("\n".join(linhas) + "\n"); print("tabela mesclada em", saida)

if __name__ == "__main__":
    if sys.argv[1:] == ["triplo6-3ds"]: aplicar_3ds()
    elif sys.argv[1:] == ["triplo6-r36s"]: aplicar_r36s()
    else: sys.exit("uso: gerar_triplo6_sombra_paridade_2026_12_27.py triplo6-3ds|triplo6-r36s")
