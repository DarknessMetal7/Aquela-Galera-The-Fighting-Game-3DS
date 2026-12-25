/* Stub citro2d/citro3d SO p/ gcc -fsyntax-only (ver 3ds.h). */
#ifndef STUB_CITRO2D_H
#define STUB_CITRO2D_H
#include "3ds.h"
#define C2D_DEFAULT_MAX_OBJECTS 4096
#define C3D_DEFAULT_CMDBUF_SIZE 0x40000
#define C3D_FRAME_SYNCDRAW 1
#define C2D_WithColor 1
enum { GPU_NEAREST=0, GPU_LINEAR=1 };
typedef struct C3D_RenderTarget C3D_RenderTarget;
typedef struct { u16 width,height; float left,top,right,bottom; }
 Tex3DS_SubTexture;
typedef struct { void*tex; const Tex3DS_SubTexture*subtex; } C2D_Image;
typedef struct { u32 cores[4]; } C2D_ImageTint;
typedef struct C2D_SpriteSheet_s* C2D_SpriteSheet;
typedef struct C2D_TextBuf_s* C2D_TextBuf;
typedef struct { void*buf; } C2D_Text;
static inline u32 C2D_Color32(u8 r,u8 g,u8 b,u8 a){
 return ((u32)a<<24)|((u32)b<<16)|((u32)g<<8)|r;}
static inline int C3D_Init(u32 a){(void)a;return 1;}
static inline void C3D_Fini(void){}
static inline void C3D_FrameBegin(u8 a){(void)a;}
static inline void C3D_FrameEnd(u8 a){(void)a;}
static inline void C3D_TexSetFilter(void*a,int b,int c){
 (void)a;(void)b;(void)c;}
static inline int C2D_Init(u32 a){(void)a;return 1;}
static inline void C2D_Fini(void){}
static inline void C2D_Prepare(void){}
static inline C3D_RenderTarget*C2D_CreateScreenTarget(int a,int b){
 (void)a;(void)b;return 0;}
static inline void C2D_SceneBegin(C3D_RenderTarget*a){(void)a;}
static inline C2D_SpriteSheet C2D_SpriteSheetLoadFromMem(
 const void*a,size_t b){(void)a;(void)b;return 0;}
static inline void C2D_SpriteSheetFree(C2D_SpriteSheet a){(void)a;}
static inline C2D_Image C2D_SpriteSheetGetImage(C2D_SpriteSheet a,
 size_t b){(void)a;(void)b;C2D_Image i={0,0};return i;}
static inline void C2D_PlainImageTint(C2D_ImageTint*a,u32 b,float c){
 (void)a;(void)b;(void)c;}
static inline int C2D_DrawImageAt(C2D_Image a,float b,float c,float d,
 const C2D_ImageTint*e,float f,float g){
 (void)a;(void)b;(void)c;(void)d;(void)e;(void)f;(void)g;return 1;}
static inline int C2D_DrawImageAtRotated(C2D_Image a,float b,float c,
 float d,float e,const C2D_ImageTint*f,float g,float h){
 (void)a;(void)b;(void)c;(void)d;(void)e;(void)f;(void)g;(void)h;return 1;}
static inline int C2D_DrawRectSolid(float a,float b,float c,float d,
 float e,u32 f){(void)a;(void)b;(void)c;(void)d;(void)e;(void)f;return 1;}
static inline int C2D_DrawLine(float a,float b,u32 c,float d,float e,
 u32 f,float g,float h){
 (void)a;(void)b;(void)c;(void)d;(void)e;(void)f;(void)g;(void)h;return 1;}
static inline int C2D_DrawTriangle(float a,float b,u32 c,float d,
 float e,u32 f,float g,float h,u32 i,float j){
 (void)a;(void)b;(void)c;(void)d;(void)e;(void)f;(void)g;(void)h;
 (void)i;(void)j;return 1;}
static inline int C2D_DrawCircleSolid(float a,float b,float c,float d,
 u32 e){(void)a;(void)b;(void)c;(void)d;(void)e;return 1;}
static inline int C2D_DrawEllipseSolid(float a,float b,float c,float d,
 float e,u32 f){(void)a;(void)b;(void)c;(void)d;(void)e;(void)f;return 1;}
static inline C2D_TextBuf C2D_TextBufNew(size_t a){(void)a;return 0;}
static inline void C2D_TextBufDelete(C2D_TextBuf a){(void)a;}
static inline void C2D_TextBufClear(C2D_TextBuf a){(void)a;}
static inline size_t C2D_TextParse(C2D_Text*a,C2D_TextBuf b,
 const char*c){(void)a;(void)b;(void)c;return 0;}
static inline void C2D_TextOptimize(C2D_Text*a){(void)a;}
static inline void C2D_TextGetDimensions(const C2D_Text*a,float b,
 float c,float*d,float*e){(void)a;(void)b;(void)c;*d=*e=0;}
static inline void C2D_DrawText(const C2D_Text*a,u32 b,float c,float d,
 float e,float f,float g,u32 h){
 (void)a;(void)b;(void)c;(void)d;(void)e;(void)f;(void)g;(void)h;}
#endif
