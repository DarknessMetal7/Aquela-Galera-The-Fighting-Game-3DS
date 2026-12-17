#!/usr/bin/env python3
# Aquela Galera 3DS: o atlas fundos (logo 348x420 + 3 cenarios 640x360)
# nao cabe numa textura 1024x1024 (tex3ds: "No atlas solution found.").
# Reduz os cenarios para 512x288 SO na copia extraida no build; o
# gfx.zip do repo fica intacto. O main.c desenha fundo/cenario com
# escala calculada pelo tamanho da subtextura, entao o layout na tela
# nao muda (512x288 empilhados + logo = 860x864, cabe no atlas).
import glob, struct, zlib

ALVO_W = 512


def ler_png(caminho):
    dados = open(caminho, 'rb').read()
    assert dados[:8] == b'\x89PNG\r\n\x1a\n', caminho
    pos = 8
    idat = b''
    plte = None
    trns = None
    w = h = bits = tipo = inter = None
    while pos < len(dados):
        tam = struct.unpack('>I', dados[pos:pos + 4])[0]
        nome = dados[pos + 4:pos + 8]
        corpo = dados[pos + 8:pos + 8 + tam]
        if nome == b'IHDR':
            w, h, bits, tipo = struct.unpack('>IIBB', corpo[:10])
            inter = corpo[12]
        elif nome == b'PLTE':
            plte = corpo
        elif nome == b'tRNS':
            trns = corpo
        elif nome == b'IDAT':
            idat += corpo
        pos += 12 + tam
    assert bits in (8, 16) and inter == 0, (caminho, bits, tipo, inter)
    canais = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[tipo]
    bruto = zlib.decompress(idat)
    passo = canais * (2 if bits == 16 else 1)
    stride = (w * canais * bits + 7) // 8
    linhas = []
    ant = bytearray(stride)
    p = 0
    for _y in range(h):
        filtro = bruto[p]
        p += 1
        linha = bytearray(bruto[p:p + stride])
        p += stride
        if filtro == 1:
            for i in range(passo, stride):
                linha[i] = (linha[i] + linha[i - passo]) & 255
        elif filtro == 2:
            for i in range(stride):
                linha[i] = (linha[i] + ant[i]) & 255
        elif filtro == 3:
            for i in range(stride):
                esq = linha[i - passo] if i >= passo else 0
                linha[i] = (linha[i] + (esq + ant[i]) // 2) & 255
        elif filtro == 4:
            for i in range(stride):
                a = linha[i - passo] if i >= passo else 0
                b = ant[i]
                c = ant[i - passo] if i >= passo else 0
                pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                linha[i] = (linha[i] + pr) & 255
        linhas.append(linha)
        ant = linha
    rgba = bytearray(w * h * 4)
    salto = 2 if bits == 16 else 1
    for y in range(h):
        linha = linhas[y]
        for x in range(w):
            o = x * passo
            d = (y * w + x) * 4
            if tipo == 6:
                rgba[d:d + 4] = bytes((linha[o], linha[o + salto],
                                       linha[o + 2 * salto], linha[o + 3 * salto]))
            elif tipo == 2:
                rgba[d:d + 4] = bytes((linha[o], linha[o + salto],
                                       linha[o + 2 * salto], 255))
            elif tipo == 0:
                g = linha[o]
                rgba[d:d + 4] = bytes((g, g, g, 255))
            elif tipo == 4:
                g = linha[o]
                rgba[d:d + 4] = bytes((g, g, g, linha[o + salto]))
            elif tipo == 3:
                idx = linha[x]
                r, g, b = plte[idx * 3:idx * 3 + 3]
                a = trns[idx] if trns and idx < len(trns) else 255
                rgba[d:d + 4] = bytes((r, g, b, a))
    return w, h, rgba


def reduzir(w, h, rgba, nw, nh):
    out = bytearray(nw * nh * 4)
    for y in range(nh):
        y0 = y * h // nh
        y1 = max(y0 + 1, (y + 1) * h // nh)
        for x in range(nw):
            x0 = x * w // nw
            x1 = max(x0 + 1, (x + 1) * w // nw)
            sr = sg = sb = sa = n = 0
            for yy in range(y0, y1):
                base = yy * w * 4
                for xx in range(x0, x1):
                    o = base + xx * 4
                    a = rgba[o + 3]
                    sr += rgba[o] * a
                    sg += rgba[o + 1] * a
                    sb += rgba[o + 2] * a
                    sa += a
                    n += 1
            d = (y * nw + x) * 4
            if sa:
                out[d:d + 4] = bytes((sr // sa, sg // sa, sb // sa, sa // n))
    return out


def gravar_png(caminho, w, h, rgba):
    def chunk(nome, corpo):
        c = nome + corpo
        return (struct.pack('>I', len(corpo)) + c
                + struct.pack('>I', zlib.crc32(c) & 0xffffffff))
    bruto = b''.join(b'\x00' + bytes(rgba[y * w * 4:(y + 1) * w * 4])
                     for y in range(h))
    png = (b'\x89PNG\r\n\x1a\n'
           + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(bruto, 9))
           + chunk(b'IEND', b''))
    open(caminho, 'wb').write(png)


def main():
    try:
        from PIL import Image
    except ImportError:
        Image = None
    for caminho in sorted(glob.glob('gfx/cenario_*.png')):
        if Image:
            im = Image.open(caminho).convert('RGBA')
            w, h = im.size
            if w <= ALVO_W:
                print(caminho, w, h, 'mantido')
                continue
            nh = round(h * ALVO_W / w)
            im.resize((ALVO_W, nh), Image.LANCZOS).save(caminho)
            print(caminho, '%dx%d -> %dx%d (PIL)' % (w, h, ALVO_W, nh))
        else:
            w, h, rgba = ler_png(caminho)
            if w <= ALVO_W:
                print(caminho, w, h, 'mantido')
                continue
            nh = round(h * ALVO_W / w)
            gravar_png(caminho, ALVO_W, nh, reduzir(w, h, rgba, ALVO_W, nh))
            print(caminho, '%dx%d -> %dx%d (stdlib)' % (w, h, ALVO_W, nh))


if __name__ == '__main__':
    main()
  
