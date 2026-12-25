/* Stubs locais SO p/ gcc -fsyntax-only sem devkitARM.
 * Nao e a libctru: tipos/assinaturas aproximados o bastante
 * p/ conferir sintaxe/tipos do nosso codigo. Build de
 * verdade = CI devkitARM + teste no 3DS real. */
#ifndef STUB_3DS_H
#define STUB_3DS_H
#include <stdint.h>
#include <stdbool.h>
#include <stddef.h>
typedef uint8_t u8; typedef uint16_t u16; typedef uint32_t u32;
typedef int8_t s8; typedef int16_t s16; typedef int32_t s32;
typedef int64_t s64; typedef uint64_t u64; typedef s32 Result;
#define R_SUCCEEDED(r) ((r)>=0)
#define R_FAILED(r) ((r)<0)
enum { GFX_TOP=0, GFX_BOTTOM=1, GFX_LEFT=0, GFX_RIGHT=1 };
enum { KEY_A=1,KEY_B=2,KEY_SELECT=4,KEY_START=8,KEY_RIGHT=16,
 KEY_LEFT=32,KEY_UP=64,KEY_DOWN=128,KEY_R=256,KEY_L=512,
 KEY_X=1024,KEY_Y=2048,KEY_ZL=1<<14,KEY_ZR=1<<15,KEY_TOUCH=1<<20 }; /* valor libctru */
typedef struct { s16 dx,dy; } circlePosition;
typedef struct { u16 px,py; } touchPosition;
static inline void gfxInitDefault(void){}
static inline void gfxSet3D(bool b){(void)b;}
static inline void gfxExit(void){}
static inline int aptMainLoop(void){return 1;}
static inline void hidScanInput(void){}
static inline u32 hidKeysDown(void){return 0;}
static inline u32 hidKeysHeld(void){return 0;}
static inline void hidCircleRead(circlePosition*p){p->dx=p->dy=0;}
static inline void hidCstickRead(circlePosition*p){p->dx=p->dy=0;}
static inline void hidTouchRead(touchPosition*p){p->px=p->py=0;}
static inline void*linearAlloc(size_t n){(void)n;return 0;}
static inline void linearFree(void*p){(void)p;}
static inline u64 svcGetSystemTick(void){return 0;}
static inline Result socInit(void*b,u32 s){(void)b;(void)s;return 0;}
static inline Result socExit(void){return 0;}
/* UDS (PvP local) */
#define UDS_BROADCAST_NETWORKNODEID 0xFFFF
#define UDS_DATAFRAME_MAXSIZE 0x5C6
#define UDS_DEFAULT_RECVBUFSIZE 0x4000
enum { UDSCONTYPE_Client=1, UDS_SENDFLAG_Default=0 };
typedef struct { u8 dados[256]; } udsBindContext;
typedef struct { u8 dados[512]; } udsNetworkStruct;
typedef struct { udsNetworkStruct network; } udsNetworkScanInfo;
typedef struct { u8 total_nodes; } udsConnectionStatus;
static inline Result udsInit(u32 a,const char*b){(void)a;(void)b;return 0;}
static inline Result udsExit(void){return 0;}
static inline Result udsCreateNetwork(udsNetworkStruct*a,const void*b,
 size_t c,udsBindContext*d,u8 e,u32 f){(void)a;(void)b;(void)c;(void)d;(void)e;(void)f;return 0;}
static inline Result udsDestroyNetwork(void){return 0;}
static inline Result udsDisconnectNetwork(void){return 0;}
static inline Result udsUnbind(udsBindContext*a){(void)a;return 0;}
static inline void udsGenerateDefaultNetworkStruct(udsNetworkStruct*a,
 u32 b,u8 c,u8 d){(void)a;(void)b;(void)c;(void)d;}
static inline Result udsScanBeacons(const void*a,size_t b,
 udsNetworkScanInfo**c,size_t*d,u32 e,u32 f,void*g,bool h){
 (void)a;(void)b;(void)c;(void)d;(void)e;(void)f;(void)g;(void)h;return 0;}
static inline Result udsConnectNetwork(udsNetworkStruct*a,const void*b,
 size_t c,udsBindContext*d,u16 e,int f,u8 g,u32 h){
 (void)a;(void)b;(void)c;(void)d;(void)e;(void)f;(void)g;(void)h;return 0;}
static inline Result udsSendTo(u16 a,u8 b,u8 f,const void*c,size_t d){
 (void)a;(void)b;(void)f;(void)c;(void)d;return 0;}
static inline Result SOCU_GetIPInfo(void*a,void*b,void*c){
 (void)a;(void)b;(void)c;return -1;}
static inline void DSP_FlushDataCache(const void*a,u32 b){
 (void)a;(void)b;}
static inline Result udsPullPacket(udsBindContext*a,void*b,size_t c,
 size_t*d,u16*e){(void)a;(void)b;(void)c;(void)d;(void)e;return 0;}
static inline Result udsGetConnectionStatus(udsConnectionStatus*a){
 (void)a;return 0;}
/* NDSP (audio.c) */
enum { NDSP_OUTPUT_STEREO=1, NDSP_INTERP_LINEAR=1,
 NDSP_FORMAT_MONO_PCM16=2 };
typedef struct { const void*data_vaddr; u32 nsamples;
 bool looping; u8 status; } ndspWaveBuf;
static inline Result ndspInit(void){return 0;}
static inline void ndspExit(void){}
static inline void ndspSetOutputMode(int a){(void)a;}
static inline void ndspChnReset(int a){(void)a;}
static inline void ndspChnSetInterp(int a,int b){(void)a;(void)b;}
static inline void ndspChnSetRate(int a,float b){(void)a;(void)b;}
static inline void ndspChnSetFormat(int a,int b){(void)a;(void)b;}
static inline void ndspChnSetMix(int a,const float*b){(void)a;(void)b;}
static inline void ndspChnWaveBufClear(int a){(void)a;}
static inline void ndspChnWaveBufAdd(int a,ndspWaveBuf*b){(void)a;(void)b;}
#endif
