#!/usr/bin/env python3
"""VAR_NOVOS_3DS_2026_12_25: atlas var dos novos + Sombra e
meio T dos novos no 3DS (0.222.0 local).

Medicao da rodada 2026-12-25 11:04 nos dados reais: Rafael/Gil/
Jao/PV e Sombra nao tinham atlas var (so os 6 principais), entao
todo token FR_VAR_* nos clips genericos que eles leem colapsava
na pose-base pelo fallback VAR_EQ do imgLut (novos: 151 tokens
distintos -> 93 imagens, 131 slots seguidos da mesma imagem;
Sombra 158 -> 93, 212) -- o mesmo colapso variante->base que o
Mobile 0.236.0 corrigiu nos principais. Os novos tambem nao
tinham meio T (indices 14-25): FR_MEIO_T* caia no idle.

Correcao na causa, mesmo padrao dos principais: var00-var53 de
joao/rafael/gil/pv/sombra gerados da folha padrao video do
Mobile (prefixos j2_/r2_/g2_/pv2_/s2_ + blends), semantica VAR
do gerar_paridade_video_2026_12_25.py, canvas do slot igual ao
dos principais (template batuta) e piso de altura mediana dos
principais; meio_14-meio_25 dos novos com semantica MEIO_T.
Variante sem pose/blend proprio e derivado declarado squash/
shear leve, nunca a mesma imagem repetida. Jhonatan (quem 8,
fora do jogavel) nao ganha atlas. Derivado nao e desenho a mao
nem igual ao video, nao declara pronto.
Uso: python3 tools/gerar_var_novos_2026_12_25.py [--dry]
"""
import hashlib
import importlib.util
import pathlib
import shutil
import sys
import zipfile

RAIZ = pathlib.Path.home() / "workspace"
spec = importlib.util.spec_from_file_location(
    "paridade", RAIZ / "jogo-luta-3ds/3ds/tools"
    / "gerar_paridade_video_2026_12_25.py")
par = importlib.util.module_from_spec(spec)
spec.loader.exec_module(par)

GFX = RAIZ / "jogo-luta-3ds/3ds/gfx"
PRINCIPAIS = ["darkness", "batuta", "nuscas", "alex", "piu", "mushi"]
# mobile, prefixo, nome 3ds, dedicadas (mesmo LUTADORES da paridade)
ALVOS = [l for l in par.LUTADORES
         if l[2] in ("joao", "rafael", "gil", "pv", "sombra")]
DRY = "--dry" in sys.argv


def refs_slot(padrao):
    por_slot = {}
    for nome in PRINCIPAIS:
        for p in GFX.glob(padrao.format(nome=nome)):
            por_slot.setdefault(par.chave_3ds(p), []).append(
                par.frac_conteudo(p))
    return par.referencias(por_slot)


def main():
    refs_var = refs_slot("{nome}_var*.png")
    refs_meio = refs_slot("meio_{nome}_*.png")
    for mob, pref, nome, _nr, ded in ALVOS:
        folha = par.Folha(mob, pref, ded)
        alvos = []
        for n in range(54):
            alvo = GFX / f"{nome}_var{n:02d}.png"
            if not DRY and not alvo.exists():
                shutil.copyfile(GFX / f"batuta_var{n:02d}.png", alvo)
            alvos.append((alvo, par.VAR[n]))
        if nome != "sombra":  # meio T 14-25 (Sombra ja tem 22)
            for i in range(14, 26):
                alvo = GFX / f"meio_{nome}_{i:02d}.png"
                if not DRY and not alvo.exists():
                    shutil.copyfile(GFX / f"meio_batuta_{i:02d}.png", alvo)
                alvos.append((alvo, par.MEIO_T[i - 14]))
        if DRY:
            print(f"dry {nome}: {len(alvos)} slots a gerar")
            continue
        refs = {**refs_var, **refs_meio}
        unicas = par.regenerar(alvos, folha, refs, par.chave_3ds)
        # t3s do var novo; meio ganha as linhas 14-25
        (GFX / f"var_{nome}.t3s").write_text(
            "--atlas -f rgba5551 -z auto\n" + "".join(
                f"{nome}_var{n:02d}.png\n" for n in range(54)))
        if nome != "sombra":
            t3s = GFX / f"meio_{nome}.t3s"
            linhas = t3s.read_text().splitlines()
            esperado = [f"meio_{nome}_{i:02d}.png" for i in range(26)]
            corpo = [l for l in linhas if l.endswith(".png")]
            if corpo != esperado:
                t3s.write_text("--atlas -f rgba5551 -z auto\n"
                               + "".join(l + "\n" for l in esperado))
        # nenhuma imagem repetida entre os arquivos do lutador
        hashes = {}
        for padrao in (f"{nome}_f*.png", f"{nome}_var*.png",
                       f"meio_{nome}_*.png"):
            for p in GFX.glob(padrao):
                hashes.setdefault(
                    hashlib.md5(p.read_bytes()).hexdigest(),
                    []).append(p.name)
        dup = [v for v in hashes.values() if len(v) > 1]
        print(f"3ds {nome}: {len(alvos)} slots gerados, "
              f"{folha.derivados} derivados declarados, "
              f"{unicas} unicas nos novos, duplicadas no "
              f"lutador={len(dup)} {dup[:4]}")
    if DRY:
        return
    base = RAIZ / "jogo-luta-3ds/3ds"
    entradas = sorted(p for p in GFX.iterdir() if p.is_file())
    with zipfile.ZipFile(base / "gfx.zip", "w",
                         zipfile.ZIP_DEFLATED) as z:
        for p in entradas:
            z.write(p, f"gfx/{p.name}")
    dados = (base / "gfx.zip").read_bytes()
    metade = len(dados) // 2
    (base / "tools/gfx.zip.parte1").write_bytes(dados[:metade])
    (base / "tools/gfx.zip.parte2").write_bytes(dados[metade:])
    with zipfile.ZipFile(base / "gfx.zip") as z:
        assert z.testzip() is None
    print(f"gfx.zip: {len(entradas)} entradas, {len(dados)} bytes, "
          f"sha256 {hashlib.sha256(dados).hexdigest()}")


if __name__ == "__main__":
    main()
