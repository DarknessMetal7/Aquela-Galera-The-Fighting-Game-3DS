#!/usr/bin/env python3
"""Walk cycle Aquela Galera 3DS (2026-12-31), espelhando Mobile wc/cr.

Mobile criou wc01..24 (contato-descida-passagem-subida-contato
espelhado, passagem wc07/wc19, contato wc01/wc13) e cr01..18
para todos. No 3DS nao cabe folha nova (heap linear 32MB,
textura ~30,4MB, todas as folhas extra carregadas no boot):
os quadros wc/cr sao reduzidos pro canvas extra 128x104 e
gravados em slots extra JA existentes de locomoção (frames
dos clips andar/correr/entrada/recuo/avanco/dash/pouso/
virar/skid do proprio lutador), mesmo canvas/atlas/heap.
Clips andar (30 tempos) e correr (18) so trocam o token de
frame: ticks/dx/dy/esc/incl/smear/hurt/hit de cada posicao
ficam identicos (0,65x, hitbox e frame data intactos).
Recuar toca o clip de andar ao contrario (fase por
distancia), entao alterna as pernas automaticamente.
Jhonatan fora: sem atlas proprio no 3DS e fora do jogavel
aguardando foto melhor (wc/cr dele existem no Mobile).
Uso: python3 3ds/tools/gerar_walk_cycle_3ds_2026_12_31.py
"""
import collections
import json
import pathlib
import re
import zipfile

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAIN = ROOT / "3ds/source/main.c"
GFX = ROOT / "3ds/gfx"
SPRITES = ROOT / "mobile/app/src/main/assets/sprites"
BACKUP_ZIP = ROOT / "3ds/tools/backup-walk-cycle-2026-12-31.zip"
BACKUP_MAIN = ROOT / "3ds/tools/main.c.antes-walk-cycle-2026-12-31.bak"
MANIFEST = ROOT / "docs/walk-cycle-2026-12-31-manifest.json"

# quem, arquivo 3ds, pasta Mobile, codigos de frame, prefixo do clip
CHARS = [
    (0, "darkness", "guigo", ["XD"], "DARK"),
    (1, "batuta", "rodolpho", ["XB"], "BATUTA"),
    (2, "nuscas", "nuscas", ["XN"], "NUSCAS"),
    (3, "piu", "piu", ["XP"], "PIU"),
    (4, "mushi", "mushi", ["XMU", "XM"], "MUSHI"),
    (5, "alex", "alex", ["XA"], "ALEX"),
    (6, "sombra", "sombra", ["XS"], None),  # clip generico
    (7, "jao", "joao", ["XJ"], "JAO"),
    (9, "rafael", "rafael", ["XR"], "RAFAEL"),
    (10, "gil", "gil", ["XG"], "GIL"),
    (11, "pv", "pv", ["XPV"], "PV"),
]
# 30 tempos <- wc24: contato 0 e 15, passagem 7-8 e 22-23
MAP_ANDAR = [round(i * 24 / 30) % 24 for i in range(30)]
FAMILIAS_OK = ("ENTRADA", "RECUO", "AVANCO", "DASH", "POUSO",
               "VIRAR", "SKID")


def frame_file(char_file, frame_name):
    m = re.match(r"FR_X[A-Z]+?(\d+)_(\d+)$", frame_name)
    if not m:
        return None
    p = GFX / f"extra_{char_file}{m.group(1)}_{m.group(2)}.png"
    return p if p.exists() else None


def parse_clips(text):
    clips = {}
    cur = None
    for line in text.splitlines():
        m = re.match(r"static const ClipQuadro (\w+)\[\d+\]=", line)
        if m:
            cur = m.group(1)
            clips[cur] = []
        if cur:
            clips[cur] += re.findall(r"CQ\((\w+)", line)
            if line.rstrip().endswith("};"):
                cur = None
    return clips


def select_slots(char_file, codes, prefix, clips, defines):
    def own(frame):
        return any(re.match(rf"FR_{c}\d", frame) for c in codes) \
            and frame in defines \
            and frame_file(char_file, frame) is not None

    andar = "CLIP_ANDAR_Q" if prefix is None \
        else f"CLIP_{prefix}_ANDAR_TICK_Q"
    correr = "CLIP_CORRER_Q" if prefix is None \
        else f"CLIP_{prefix}_CORRER_TICK_Q"
    slots = []
    for clip in (andar, correr):
        for f in clips.get(clip, []):
            if own(f) and f not in slots:
                slots.append(f)
    # depois: frames proprios em clips de locomoção/transicao
    extra = []
    for clip, frames in clips.items():
        if any(k in clip for k in FAMILIAS_OK) and "VIRAR_ANDAR" not in clip:
            for f in frames:
                if own(f) and f not in slots and f not in extra:
                    extra.append(f)
    extra.sort(key=lambda f: defines[f])
    slots += extra
    if len(slots) < 42:  # ultimo recurso: idle
        idle = [f for clip, frames in clips.items() if "IDLE" in clip
                for f in frames if own(f) and f not in slots]
        idle.sort(key=lambda f: defines[f])
        slots += idle
    assert len(slots) >= 42, (char_file, len(slots))
    return slots[:42], andar, correr


def downscale(src, dst):
    im = Image.open(src).convert("RGBA")
    w, h = im.size
    scale = min(104 / h, 128 / w)
    nw, nh = max(1, round(w * scale)), max(1, round(h * scale))
    im = im.resize((nw, nh), Image.LANCZOS)
    # limpa halo de alpha quase zero da reducao
    px = im.load()
    for y in range(nh):
        for x in range(nw):
            if px[x, y][3] < 8:
                px[x, y] = (0, 0, 0, 0)
    canvas = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    canvas.alpha_composite(im, ((128 - nw) // 2, 104 - nh))
    canvas.save(dst)


def replace_clip_frames(text, clip, new_frames):
    pat = re.compile(
        r"(static const ClipQuadro " + clip + r"\[\d+\]=\{)(.*?)(\};)",
        re.S)
    m = pat.search(text)
    assert m, clip
    body = m.group(2)
    old = re.findall(r"CQ\((\w+)", body)
    assert len(old) == len(new_frames), (clip, len(old), len(new_frames))
    it = iter(new_frames)
    body = re.sub(r"CQ\(\w+", lambda _: "CQ(" + next(it), body)
    return text[:m.start()] + m.group(1) + body + m.group(3) + text[m.end():]


def main():
    text = MAIN.read_text(errors="ignore")
    defines = {n: int(v) for n, v in
               re.findall(r"#define (FR_X\w+) (\d+)", text)}
    clips = parse_clips(text)
    manifest = {"map_andar_30_para_wc24": MAP_ANDAR, "personagens": {}}
    wc_slots = {}   # quem -> [24 frame names]
    cr_slots = {}   # quem -> [18 frame names]
    andar_frames = {}   # quem -> [30]
    correr_frames = {}  # quem -> [18]

    plan = []
    for quem, char_file, mobile, codes, prefix in CHARS:
        slots, andar_clip, correr_clip = select_slots(
            char_file, codes, prefix, clips, defines)
        wc, cr = slots[:24], slots[24:42]
        wc_slots[quem], cr_slots[quem] = wc, cr
        andar_frames[quem] = [wc[MAP_ANDAR[i]] for i in range(30)]
        correr_frames[quem] = list(cr)
        plan.append((quem, char_file, mobile, wc, cr,
                     andar_clip, correr_clip))
        manifest["personagens"][char_file] = {
            "quem": quem, "wc_slots": wc, "cr_slots": cr,
            "andar_clip": andar_clip, "correr_clip": correr_clip}

    # backup uma unica vez (originais antes da primeira gravacao)
    if not BACKUP_ZIP.exists():
        with zipfile.ZipFile(BACKUP_ZIP, "w", zipfile.ZIP_DEFLATED) as z:
            for quem, char_file, mobile, wc, cr, _, _ in plan:
                for f in wc + cr:
                    p = frame_file(char_file, f)
                    z.write(p, f"3ds/gfx/{p.name}")
        print("backup:", BACKUP_ZIP)
    if not BACKUP_MAIN.exists():
        BACKUP_MAIN.write_text(text)
        print("backup:", BACKUP_MAIN)

    # grava PNGs wc/cr reduzidos nos slots existentes
    for quem, char_file, mobile, wc, cr, _, _ in plan:
        for i, f in enumerate(wc, 1):
            downscale(SPRITES / mobile / "skin1" / f"wc{i:02d}.png",
                      frame_file(char_file, f))
        for i, f in enumerate(cr, 1):
            downscale(SPRITES / mobile / "skin1" / f"cr{i:02d}.png",
                      frame_file(char_file, f))
        print(char_file, "wc24+cr18 gravados")

    # religa clips (so o token de frame de cada posicao)
    for quem, char_file, mobile, wc, cr, andar_clip, correr_clip in plan:
        text = replace_clip_frames(text, andar_clip, andar_frames[quem])
        text = replace_clip_frames(text, correr_clip, correr_frames[quem])

    # variantes de andar/correr: mesma fase do clip novo
    quem_por_prefixo = {p: q for q, _, _, _, p in CHARS if p}
    n_var = 0

    def fix_var(m):
        nonlocal n_var
        quem, clip, qi, var, frame = m.groups()
        quem, qi = int(quem), int(qi)
        if "VIRAR" in clip:
            return m.group(0)
        if clip == "CLIP_ANDAR" or clip.endswith("_ANDAR_TICK"):
            novo = andar_frames[quem][qi % 30]
        elif clip == "CLIP_CORRER" or clip.endswith("_CORRER_TICK"):
            novo = correr_frames[quem][qi % 18]
        else:
            return m.group(0)
        if novo != frame:
            n_var += 1
        return "{%s,%s,%s,%s,%s}" % (quem, clip, qi, var, novo)

    text = re.sub(r"\{(\d+),(CLIP_\w+),(\d+),(\d+),(FR_\w+)\}",
                  fix_var, text)
    print("variantes reapontadas:", n_var)

    # passada geometrica (sem deslize): abertura dos pes no
    # contato wc01 Alex 0,478x378px no canvas 440 -> passada
    # do ciclo ~132px da tela de cima = vel*34/escala; correr
    # cr01 0,764x356 no canvas 425 -> ~206px = vel*50/escala.
    old = """ return FICHAS[l->quem].vel*(correndo?84.0f:66.0f)/
  FICHAS[l->quem].escala;}"""
    new = """ /* WALK_CYCLE_2026_12_31: passada geometrica do
  * wc/cr do Mobile (abertura dos pes no contato:
  * andar 0,478x378/440 e correr 0,764x356/425 do
  * Alex, altura de luta 386): ciclo andar ~132px e
  * correr ~206px da tela de cima, sem deslizar o pe
  * plantado (antes 66/84 = ciclo ~2x a passada real,
  * pe escorregava pra frente). So fase: velocidade,
  * 0,65x, hitbox e frame data intactos. */
 return FICHAS[l->quem].vel*(correndo?50.0f:34.0f)/
  FICHAS[l->quem].escala;}"""
    if old in text:
        text = text.replace(old, new)
        print("passada recalibrada")

    # intro Alex: 286px em 3s, passada na altura 216 =
    # 2x0,478x378x216/440 = 177px -> 1,61 ciclo = 48,4
    # tempos do clip (antes e*60 = 2 ciclos, deslizando).
    old_intro = "pose=introPoseClip(CLIP_ALEX_ANDAR_TICK,(int)(e*60.0f));"
    new_intro = """/* WALK_CYCLE_2026_12_31: fase pela
     * distancia com a passada real do wc (177px na
     * altura 216): 286px = 1,61 ciclo = 48,4 tempos;
     * fator X comprime dx e passada juntos, sem
     * deslizar em nenhuma variante. */
    pose=introPoseClip(CLIP_ALEX_ANDAR_TICK,(int)(e*48.4f));"""
    if old_intro in text:
        text = text.replace(old_intro, new_intro)
        print("intro Alex sincronizada")

    # ending cena 2: ciclo wc do proprio lutador pela
    # distancia percorrida (passada ~156px virtuais na
    # altura 202), no lugar das 4 poses base repetidas.
    old_cyc = """ static const int cycAndar[4]={FR_ANDAR,FR_ANDAR3,
  FR_ANDAR2,FR_ANDAR3};"""
    new_cyc = """ /* WALK_CYCLE_2026_12_31: clip de andar wc de
  * cada um (Sombra no generico, Jhonatan fora) */
 static const short clipAndarEnding[12]={
  CLIP_DARK_ANDAR_TICK,CLIP_BATUTA_ANDAR_TICK,
  CLIP_NUSCAS_ANDAR_TICK,CLIP_PIU_ANDAR_TICK,
  CLIP_MUSHI_ANDAR_TICK,CLIP_ALEX_ANDAR_TICK,
  CLIP_ANDAR,CLIP_JAO_ANDAR_TICK,CLIP_ANDAR,
  CLIP_RAFAEL_ANDAR_TICK,CLIP_GIL_ANDAR_TICK,
  CLIP_PV_ANDAR_TICK};"""
    if old_cyc in text:
        text = text.replace(old_cyc, new_cyc)
        old_pose = """    spriteSuave(32+i,quem,0,cycAndar[(endingTimer/9+i)%4],
     xs[i],pess[i],alts[i],virado,1,0);"""
        new_pose = """    float iniX=(slot<480?-95:1055);
    float dist=fabsf(xs[i]-iniX);
    int passoWc=(int)(dist/156.0f*30.0f)+i*7;
    spriteSuave(32+i,quem,0,
     introPoseClip(clipAndarEnding[quem],passoWc),
     xs[i],pess[i],alts[i],virado,1,0);"""
        assert old_pose in text
        # slot precisa existir no segundo laco
        text = text.replace(
            "  int quem=elenco[i];\n  int virado=venc[i]?1:(xs[i]>480?-1:1);",
            "  int quem=elenco[i];\n"
            "  float slot=n>=11?slots11[i]:slots10[i];\n"
            "  int virado=venc[i]?1:(xs[i]>480?-1:1);", 1)
        text = text.replace(old_pose, new_pose)
        print("ending cena 2 com ciclo wc")

    # Sombra forma padrao: slot wc/cr do estilo copiado ->
    # slot wc/cr equivalente da Sombra (mesma coluna)
    ordem = [q for q, *_ in CHARS]
    sombra_row = ordem.index(6)

    def table(name, slots_by_quem, n):
        rows = []
        for q in ordem:
            vals = ",".join(str(defines[f]) for f in slots_by_quem[q])
            rows.append(" {" + vals + "}")
        return (f"static const short {name}[{len(ordem)}][{n}]={{\n"
                + ",\n".join(rows) + "};")

    marker = "/* WALK_CYCLE_2026_12_31 slots wc/cr por lutador"
    if marker not in text:
        bloco = (marker + " (linha = ordem\n"
                 " * 0,1,2,3,4,5,6,7,9,10,11; coluna = wc01..24/\n"
                 " * cr01..18 do Mobile reduzidos nos slots extra\n"
                 " * existentes, heap identico) */\n"
                 + table("WALK_WC_SLOT", wc_slots, 24) + "\n"
                 + table("WALK_CR_SLOT", cr_slots, 18) + "\n")
        anchor = "static int sombraFrameDoEstado(int clipId,int pose){"
        assert anchor in text
        text = text.replace(anchor, bloco + anchor, 1)
        lookup = """static int sombraFrameDoEstado(int clipId,int pose){
 /* WALK_CYCLE_2026_12_31: andar/correr da forma
  * padrao le o wc/cr da propria Sombra na mesma
  * coluna do ciclo (sem cair no equivalente antigo
  * de perna repetida do estilo copiado) */
 if(pose>=306&&(clipId==CLIP_ANDAR||clipId==CLIP_CORRER||
    clipId==CLIP_DARK_ANDAR_TICK||clipId==CLIP_DARK_CORRER_TICK||
    clipId==CLIP_BATUTA_ANDAR_TICK||clipId==CLIP_BATUTA_CORRER_TICK||
    clipId==CLIP_NUSCAS_ANDAR_TICK||clipId==CLIP_NUSCAS_CORRER_TICK||
    clipId==CLIP_PIU_ANDAR_TICK||clipId==CLIP_PIU_CORRER_TICK||
    clipId==CLIP_MUSHI_ANDAR_TICK||clipId==CLIP_MUSHI_CORRER_TICK||
    clipId==CLIP_ALEX_ANDAR_TICK||clipId==CLIP_ALEX_CORRER_TICK||
    clipId==CLIP_JAO_ANDAR_TICK||clipId==CLIP_JAO_CORRER_TICK||
    clipId==CLIP_RAFAEL_ANDAR_TICK||clipId==CLIP_RAFAEL_CORRER_TICK||
    clipId==CLIP_GIL_ANDAR_TICK||clipId==CLIP_GIL_CORRER_TICK||
    clipId==CLIP_PV_ANDAR_TICK||clipId==CLIP_PV_CORRER_TICK)){
  for(int r=0;r<11;r++)for(int c=0;c<24;c++)
   if(WALK_WC_SLOT[r][c]==pose)return WALK_WC_SLOT[6][c];
  for(int r=0;r<11;r++)for(int c=0;c<18;c++)
   if(WALK_CR_SLOT[r][c]==pose)return WALK_CR_SLOT[6][c];}"""
        text = text.replace(anchor, lookup, 1)
        print("tabela Sombra wc/cr inserida")

    MAIN.write_text(text)
    MANIFEST.write_text(json.dumps(manifest, indent=1, ensure_ascii=False))
    print("main.c e manifest escritos")


if __name__ == "__main__":
    main()
