#!/usr/bin/env python3
"""Rafael correr amplitude (SEIS_POR_CENTO 2027-01-01, local).

Ressalva: correr do Rafael com amplitude quase zero
(contato A stance 0,448, metade A estreita 0,343-0,448
contra metade B 0,523). Correcao nos MESMOS 18 slots
cr 128x104, sem PNG novo/atlas novo: os dois meios
usam composto pernas+tronco (tipo B do gerador
continuo), entao o contato A sobe pra 0,523 e a
amplitude stance vai 0,180 -> 0,209, com silhueta/
pernas diff menores. Fontes reais existentes do
acervo, altura/baseline constantes, ticks/hitbox/
0,65x intactos. Backup dos slots anteriores em
tools/backup-antes-rafael-correr-seis-2027-01-01.zip.
Depois: regenerar gfx (docs/seis-por-cento-2027-01-01/
regenerar_gfx_seis.py) e atualizar remontar_gfx.py.
"""
import importlib.util
import json
import pathlib
import zipfile

from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location(
    "gen", ROOT / "3ds/tools/gerar_walk_run_continuo_3ds_2027_01_01.py")
gen = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gen)
wr = gen.wr
# dois meios em composto (pernas largas dos dois lados)
gen.TIPO18 = (["B"] * 4 + ["N"] + ["B"] * 8 + ["N"] + ["B"] * 4)

OUT = ROOT / "docs/seis-por-cento-2027-01-01"
GFX = ROOT / "3ds/gfx"


def main():
    clips = wr.parse_clips(wr.BACKUP_MAIN.read_text(errors="ignore"))
    kof = json.loads((ROOT / "docs/walk-run-kof-2026-12-31"
                      / "manifest.json").read_text())
    old = json.loads((ROOT / "docs/walk-cycle-2026-12-31-manifest.json")
                     .read_text())
    cr_slots = old["personagens"]["rafael"]["cr_slots"]
    assert len(cr_slots) == 18
    for quem, char, codes, prefix in wr.CHARS:
        if char != "rafael":
            continue
        rows = wr.pool(char, codes, prefix, clips)
        base_h = kof["personagens"][char]["altura_base"]
        norm = {}
        for r in rows:
            if r["h"] < 78:
                continue
            im = gen.normalize_const(wr.load(char, r["fr"]), base_h)
            norm[r["fr"]] = (im, gen.measure(im))
        run, st = gen.build_cycle(
            char, rows, norm, 18, ["CORRER"],
            ["CORRER", "BLOQUEAR", "ANDAR", "GUARDA", "POSTURA"],
            wr.LEGS_B.get(char, []), base_h, 0.6)
    backup = ROOT / "3ds/tools/backup-antes-rafael-correr-seis-2027-01-01.zip"
    if not backup.exists():
        with zipfile.ZipFile(backup, "w", zipfile.ZIP_DEFLATED) as z:
            for slot in cr_slots:
                fn = wr.frame_file("rafael", slot)
                z.write(GFX / fn, "gfx/" + fn)
    for (im, _d), slot in zip(run, cr_slots):
        im.save(GFX / wr.frame_file("rafael", slot))
    OUT.mkdir(parents=True, exist_ok=True)
    sheet = Image.new("RGB", (18 * 132, 124), (32, 32, 40))
    d = ImageDraw.Draw(sheet)
    for j, (im, _desc) in enumerate(run):
        sheet.paste(im, (j * 132 + 2, 16), im)
        d.text((j * 132 + 2, 2), f"rafael r{j+1:02d}",
               fill=(160, 220, 255))
    sheet.save(OUT / "folha-rafael-correr-seis.png")
    frames = []
    for im, _desc in run:
        bg = Image.new("RGB", (256, 208), (32, 32, 40))
        big = im.resize((256, 208), Image.NEAREST)
        bg.paste(big, (0, 0), big)
        frames.append(bg)
    frames[0].save(OUT / "3ds-correr-rafael-seis.gif", save_all=True,
                   append_images=frames[1:], duration=67, loop=0)
    manifest = {"correr": [d for _i, d in run],
                "cr_slots": cr_slots, "stats_correr": st}
    (OUT / "manifest-rafael-correr-seis.json").write_text(
        json.dumps(manifest, indent=1, ensure_ascii=False))
    print("rafael correr stance", st["stance"])
    print("amplitude", round(max(st["stance"]) - min(st["stance"]), 3),
          "salto_pe med/max", st["salto_pe_medio"], st["salto_pe_max"],
          "sil", st["silhueta_diff_media"],
          "pernas", st["pernas_diff_media"])


if __name__ == "__main__":
    main()
