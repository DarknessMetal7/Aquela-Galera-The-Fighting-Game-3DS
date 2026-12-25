#!/usr/bin/env python3
# 0.185.0 remodelacao 3DS (2026-12-23, local, sem subir):
# saida sem vazamento, tela de baixo centralizada, altura
# de golpe direcional respeitada, garra etapa 3 igual ao
# soco, narrador sintetizado com emocao, 3D desligado.
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent

def troca(path, pares):
    s = path.read_text(encoding='utf-8')
    orig = s
    for velho, novo in pares:
        if novo in s:
            continue  # ja aplicado (novo pode conter o velho)
        if s.count(velho) != 1:
            sys.exit(f'FALHA {path.name}: ocorrencias={s.count(velho)} de {velho[:70]!r}')
        s = s.replace(velho, novo)
    if s != orig:
        path.write_text(s, encoding='utf-8')
        print('editado', path.name)
    else:
        print('sem mudanca', path.name)

main = ROOT / 'source/main.c'
troca(main, [
("""/* 0.184.0 BATUTA_MORPHS_DEFORMADOS_2026_12_23 (local,""",
 """/* 0.185.0 REMODELACAO_2026_12_23 (local, sem subir,
 * nao declara pronto): saida limpa (varSheets/meioSheets
 * liberados, log so depois da limpeza, audio libera
 * narrador+motivos dos 12), gfxSet3D(false) explicito
 * (Old 3DS, sem 3D), tela de baixo com retrato proprio
 * CENTRADO + nome/estilo centrados (luta touch mantem
 * botoes), altura do golpe direcional respeitada no
 * contato e no boneco (Rafael alto, PV baixo, giro do
 * Nuscas alto), garra etapa 3 com alcance do soco
 * (x1 50->52), narrador sintetizado em silabas com
 * emocao 3 entediado/5 entusiasmado/7+ muito empolgado
 * (sem voz gravada, honesto). Nenhum sprite/atlas novo:
 * gfx.zip e partes intactos. Derivado declarado. */
/* 0.184.0 BATUTA_MORPHS_DEFORMADOS_2026_12_23 (local,"""),
('#define VERSAO_JOGO "0.184.0"', '#define VERSAO_JOGO "0.185.0"'),
# garra etapa 3: alcance igual ao soco (52+4=56)
("""static const Caixa GARRA_HIT[3]={{18,56,78,108},{16,54,66,102},
 {14,50,58,124}};""",
 """static const Caixa GARRA_HIT[3]={{18,56,78,108},{16,54,66,102},
 {14,52,58,124}}; /* 0.185.0 etapa 3 = alcance do soco */"""),
# boneco defende tudo: mesma altura do contato
("""   if(o->atkTimer>0)alt=o->dirTipo?
    ((o->quem==4&&o->dirTipo==1)?3:
     (o->quem==2&&o->dirTipo==1)?2:0):o->atkAltura;""",
 """   if(o->atkTimer>0)alt=(o->quem==4&&o->dirTipo==1)?3:
    o->atkAltura?o->atkAltura:
    (o->quem==2&&o->dirTipo)?2:0; /* 0.185.0 idem contato */"""),
# contato: altura direcional nao se perde
("""    int alturaHit=l->dirTipo?
     ((l->quem==4&&l->dirTipo==1)?3: /* agarrao: nao defende */
      (l->quem==2&&l->dirTipo==1)?2:0) /* chute giratorio alto */
     :l->atkAltura;""",
 """    /* 0.185.0 altura declarada vale tambem no direcional:
     * Rafael compasso alto, PV rush baixo, giro Nuscas alto;
     * agarrao do Mushi segue indefensavel (3) */
    int alturaHit=(l->quem==4&&l->dirTipo==1)?3:
     l->atkAltura?l->atkAltura:
     (l->quem==2&&l->dirTipo)?2:0;"""),
# tela de baixo centralizada (fora da luta touch)
(""" float rx=touchLuta?8:16,ry=touchLuta?6:52;
 float rl=touchLuta?54:120;""",
 """ /* 0.185.0 retrato proprio CENTRADO na tela de baixo
  * (centro 160; luta touch mantem canto + botoes) */
 float rx=touchLuta?8:104,ry=touchLuta?6:26;
 float rl=touchLuta?54:112;"""),
("""  int nl=(int)strlen(f->nome);
  texto(148,82,nl>14?0.52f:nl>10?0.62f:0.78f,
   COR(255,255,255),f->nome);
  texto(148,116,0.46f,COR(250,204,21),
   estilo[assombLocal?IDX_ASSOMBRADO:quem]);
  if(tela==TELA_SELECAO&&escolhaBloqueada(selJogador))
   texto(148,142,0.44f,COR(255,150,150),
    "BLOQUEADO: zere o Arcade");}""",
 """  int nl=(int)strlen(f->nome);
  textoCentro(160,146,nl>14?0.52f:nl>10?0.62f:0.72f,
   COR(255,255,255),f->nome);
  textoCentro(160,174,0.46f,COR(250,204,21),
   estilo[assombLocal?IDX_ASSOMBRADO:quem]);
  if(tela==TELA_SELECAO&&escolhaBloqueada(selJogador))
   textoCentro(160,194,0.42f,COR(255,150,150),
    "BLOQUEADO: zere o Arcade");}"""),
("""  if(rodape[0])textoCentro(160,208,0.46f,
   COR(250,204,21),rodape);}}""",
 """  if(rodape[0])textoCentro(160,218,0.44f,
   COR(250,204,21),rodape);}}"""),
# 3D desligado explicito (Old 3DS / sem efeito 3D)
(" gfxInitDefault();C3D_Init(C3D_DEFAULT_CMDBUF_SIZE);",
 " gfxInitDefault();gfxSet3D(false); /* sem 3D, Old ok */\n C3D_Init(C3D_DEFAULT_CMDBUF_SIZE);"),
# saida: liberar var/meio, log depois da limpeza
(""" logJogoTela(logNomeTela(tela));
 logJogoEncerrar(sair?"saiu_pelo_jogo":"sistema_fechou");
 pvpFecharTransporte(); /* fecha UDS/SOC se sair no meio do PvP */
 audioExit();""",
 """ logJogoTela(logNomeTela(tela));
 pvpFecharTransporte(); /* fecha UDS/SOC se sair no meio do PvP */
 audioExit();"""),
(""" if(fundos)C2D_SpriteSheetFree(fundos);
 if(cenarios)C2D_SpriteSheetFree(cenarios);
 if(retratos)C2D_SpriteSheetFree(retratos);
 C2D_TextBufDelete(textBuf);C2D_Fini();C3D_Fini();gfxExit();return 0;}""",
 """ if(fundos)C2D_SpriteSheetFree(fundos);
 if(cenarios)C2D_SpriteSheetFree(cenarios);
 if(retratos)C2D_SpriteSheetFree(retratos);
 /* 0.185.0 variantes/meios tambem liberados na saida
  * (antes vazavam: crash/fechamento sujo no HOME) */
 for(int i=0;i<6;i++)if(varSheets[i]){
  C2D_SpriteSheetFree(varSheets[i]);varSheets[i]=NULL;}
 for(int i=0;i<N_SELECAO;i++)if(meioSheets[i]){
  C2D_SpriteSheetFree(meioSheets[i]);meioSheets[i]=NULL;}
 /* log fecha SO depois da limpeza: se algo travar aqui,
  * a ultima linha nao mente que saiu limpo */
 logJogoEncerrar(sair?"saiu_pelo_jogo":"sistema_fechou");
 C2D_TextBufDelete(textBuf);C2D_Fini();C3D_Fini();gfxExit();return 0;}"""),
])

audio = ROOT / 'source/audio.c'
troca(audio, [
# helper do narrador apos silabaBla
("""static void blaRapido(Render *r,float inicio,int n,float passo,""",
 """/* 0.185.0 NARRADOR sintetizado em silabas abstratas com
 * emocao (honesto: NAO e voz gravada nem fala como o
 * video): marco 3 meio entediado (grave, lento, descendo,
 * fraco), marco 5 entusiasmo (5 silabas subindo, sino),
 * marco 7+ muito empolgado (7 silabas rapidas mais
 * agudas, plateia sintetizada + baque). */
static void chamadaNarrador(Render *r,int marco){
 if(marco==3){
  static const float ini[3]={235,218,198};
  for(int i=0;i<3;i++)
   silabaBla(r,i*0.17f,0.20f,ini[i],ini[i]*0.88f,0.20f);}
 else if(marco==5){
  static const float sobe[5]={1.0f,1.12f,1.05f,1.26f,1.42f};
  for(int i=0;i<5;i++){float f=295.0f*sobe[i];
   silabaBla(r,i*0.085f,i==4?0.20f:0.10f,f,
    f*(i==4?1.08f:0.94f),0.30f);}
  tomMidi(r,0.34f,0.30f,93,0.16f,ONDA_TRI,0.001f,11.0f);
  tom(r,0.34f,0.24f,220,90,0.30f,ONDA_SENO,0.001f,12.0f,0,0);}
 else{
  static const float sobe[7]={1.0f,1.10f,1.04f,1.20f,
                              1.14f,1.34f,1.52f};
  for(int i=0;i<7;i++){float f=330.0f*sobe[i];
   silabaBla(r,i*0.062f,i==6?0.24f:0.075f,f,
    f*(i==6?1.10f:0.95f),0.33f);}
  ruido(r,0.30f,0.30f,0.16f,0.30f,0,0.06f,4.0f);
  tomMidi(r,0.37f,0.30f,101,0.18f,ONDA_TRI,0.001f,10.0f);
  tom(r,0.37f,0.28f,260,70,0.48f,ONDA_SENO,0.001f,11.0f,0,0);}}
static void blaRapido(Render *r,float inicio,int n,float passo,"""),
(""" r=abrirRender(0.46f,127); /* 2026-12-22 NARRADOR marco 5:
  * entusiasmo do video, 3 notas subindo + sino curto
  * (diferente do sino de primeiro golpe, agudo unico;
  * original, sem voz gravada) */
 tomMidi(&r,0,0.34f,76,0.34f,ONDA_TRI,0.002f,8.0f);
 tomMidi(&r,0.11f,0.34f,81,0.36f,ONDA_TRI,0.002f,8.0f);
 tomMidi(&r,0.22f,0.40f,88,0.40f,ONDA_TRI,0.002f,7.0f);
 tomMidi(&r,0.22f,0.30f,93,0.20f,ONDA_TRI,0.001f,11.0f);
 tom(&r,0.22f,0.24f,220,90,0.35f,ONDA_SENO,0.001f,12.0f,0,0);
 narradorComboSom=fecharRender(&r);
 r=abrirRender(0.58f,128); /* NARRADOR marco 3: meio
  * entediado -- notas graves DESCENDO devagar, fracas */
 tomMidi(&r,0,0.50f,57,0.22f,ONDA_TRI,0.01f,4.0f);
 tomMidi(&r,0.16f,0.48f,55,0.20f,ONDA_TRI,0.01f,4.0f);
 tomMidi(&r,0.34f,0.52f,53,0.18f,ONDA_TRI,0.01f,3.5f);
 narradorCombo3Som=fecharRender(&r);
 r=abrirRender(0.56f,129); /* NARRADOR marco 7+: muito
  * empolgado/impressionado -- 4 notas rapidas subindo
  * mais alto + sino + baque */
 tomMidi(&r,0,0.40f,81,0.38f,ONDA_TRI,0.002f,8.0f);
 tomMidi(&r,0.09f,0.40f,86,0.40f,ONDA_TRI,0.002f,8.0f);
 tomMidi(&r,0.18f,0.42f,91,0.44f,ONDA_TRI,0.002f,7.0f);
 tomMidi(&r,0.27f,0.48f,96,0.48f,ONDA_TRI,0.002f,6.0f);
 tomMidi(&r,0.27f,0.34f,101,0.24f,ONDA_TRI,0.001f,10.0f);
 tom(&r,0.27f,0.28f,260,70,0.55f,ONDA_SENO,0.001f,11.0f,0,0);
 ruido(&r,0.27f,0.12f,0.30f,0.50f,0,0.001f,24.0f);
 narradorCombo7Som=fecharRender(&r);}""",
 """ /* 0.185.0 narrador em silabas sintetizadas com emocao
  * (chamadaNarrador; sem voz gravada, honesto) */
 r=abrirRender(0.58f,127);chamadaNarrador(&r,5);
 narradorComboSom=fecharRender(&r);
 r=abrirRender(0.62f,128);chamadaNarrador(&r,3);
 narradorCombo3Som=fecharRender(&r);
 r=abrirRender(0.64f,129);chamadaNarrador(&r,7);
 narradorCombo7Som=fecharRender(&r);}"""),
# audioExit: motivos dos 12 + narrador
(""" for(int q=0;q<6;q++)for(int i=0;i<6;i++)
  if(motivos[q][i].buf)linearFree(motivos[q][i].buf);""",
 """ for(int q=0;q<12;q++)for(int i=0;i<6;i++) /* 0.185.0 12 */
  if(motivos[q][i].buf)linearFree(motivos[q][i].buf);
 if(narradorComboSom.buf)linearFree(narradorComboSom.buf);
 if(narradorCombo3Som.buf)linearFree(narradorCombo3Som.buf);
 if(narradorCombo7Som.buf)linearFree(narradorCombo7Som.buf);"""),
])

stub = ROOT / 'tools/stubs/3ds.h'
troca(stub, [
("static inline void gfxInitDefault(void){}",
 "static inline void gfxInitDefault(void){}\nstatic inline void gfxSet3D(bool b){(void)b;}"),
])
print('OK aplicar 0.185.0')
