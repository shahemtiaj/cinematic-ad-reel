#include <stdint.h>
#include <math.h>
#include <string.h>
#define C(v,a,b) ((v)<(a)?(a):((v)>(b)?(b):(v)))
static inline int d255(int x){x+=128;return (x+(x>>8))>>8;}
// premultiplied BGRA over BGR, integer pos
void over(uint8_t*d,int dw,int dh,const uint8_t*s,int sw,int sh,int x,int y,int op){
  int x0=x<0?-x:0,y0=y<0?-y:0,x1=x+sw>dw?dw-x:sw,y1=y+sh>dh?dh-y:sh; if(x1<=x0||op<=0)return;
  for(int j=y0;j<y1;j++){const uint8_t*p=s+(j*sw+x0)*4;uint8_t*q=d+((y+j)*dw+x+x0)*3;
    for(int i=x0;i<x1;i++,p+=4,q+=3){int a=p[3]*op>>8; int ia=255-a; if(!p[3])continue;
      q[0]=C((p[0]*op>>8)+d255(q[0]*ia),0,255);q[1]=C((p[1]*op>>8)+d255(q[1]*ia),0,255);q[2]=C((p[2]*op>>8)+d255(q[2]*ia),0,255);}}
}
// homography sampled over: Hi maps dst->src (row-major 9), bbox given, optional clip rect in dst
void warp(uint8_t*d,int dw,int dh,const uint8_t*s,int sw,int sh,const float*H,int bx0,int by0,int bx1,int by1,int op){
  bx0=C(bx0,0,dw);bx1=C(bx1,0,dw);by0=C(by0,0,dh);by1=C(by1,0,dh); if(op<=0)return;
  for(int j=by0;j<by1;j++){uint8_t*q=d+(j*dw+bx0)*3;
    for(int i=bx0;i<bx1;i++,q+=3){
      float w=H[6]*i+H[7]*j+H[8],u=(H[0]*i+H[1]*j+H[2])/w,v=(H[3]*i+H[4]*j+H[5])/w;
      if(u<=-1||v<=-1||u>=sw||v>=sh)continue;
      int iu=(int)floorf(u),iv=(int)floorf(v);int fu=(int)((u-iu)*64),fv=(int)((v-iv)*64);
      int c[4]={0,0,0,0};
      for(int b=0;b<2;b++)for(int a=0;a<2;a++){int xx=iu+a,yy=iv+b; if(xx<0||yy<0||xx>=sw||yy>=sh)continue;
        int wt=(a?fu:64-fu)*(b?fv:64-fv);const uint8_t*p=s+(yy*sw+xx)*4;c[0]+=p[0]*wt;c[1]+=p[1]*wt;c[2]+=p[2]*wt;c[3]+=p[3]*wt;}
      if(!(c[3]>>12))continue; int al=((c[3]+2048)>>12)*op>>8,ia=255-al;
      for(int k=0;k<3;k++)q[k]=C((((c[k]+2048)>>12)*op>>8)+d255(q[k]*ia),0,255);
    }}
}
void matte(uint8_t*d,const uint8_t*f,const uint8_t*m,int n){for(int i=0;i<n;i++){int a=m[i];if(!a)continue;for(int k=0;k<3;k++)d[i*3+k]=d255(d[i*3+k]*(255-a)+f[i*3+k]*a);}}
void fill(uint8_t*d,int n,int b,int g,int r,int a){int c[3]={b*a,g*a,r*a};for(int i=0;i<n;i++)for(int k=0;k<3;k++)d[i*3+k]=d255(d[i*3+k]*(255-a)+c[k]);}
void fillm(uint8_t*d,const uint8_t*m,int n,int b,int g,int r,int op){int c[3]={b,g,r};for(int i=0;i<n;i++){int a=m[i]*op>>8;if(!a)continue;for(int k=0;k<3;k++)d[i*3+k]=d255(d[i*3+k]*(255-a)+c[k]*a);}}
// vertical scrim: desaturate + darken by per-row alpha
void scrim(uint8_t*d,int w,int h,const uint8_t*al,int b,int g,int r,int desat){
  for(int y=0;y<h;y++){int a=al[y];if(!a)continue;int ds=a*desat>>8;uint8_t*q=d+y*w*3;
    for(int x=0;x<w;x++,q+=3){int l=(q[0]*29+q[1]*150+q[2]*77)>>8;int B=q[0]+((l-q[0])*ds>>8),G=q[1]+((l-q[1])*ds>>8),R=q[2]+((l-q[2])*ds>>8);
      q[0]=d255(B*(255-a)+b*a);q[1]=d255(G*(255-a)+g*a);q[2]=d255(R*(255-a)+r*a);}}
}
void screen(uint8_t*d,const uint8_t*s,int n){for(int i=0;i<n;i++)d[i]=255-d255((255-d[i])*(255-s[i]));}
static inline uint32_t hs(uint32_t x){x^=x>>16;x*=0x7feb352d;x^=x>>15;x*=0x846ca68b;x^=x>>16;return x;}
// dust: cells of sprite fly away. p 0..1
void dust(uint8_t*d,int dw,int dh,const uint8_t*s,int sw,int sh,float X,float Y,float sc,float p,int cs,int seed){
  int nx=sw/cs,ny=sh/cs;
  for(int cy=0;cy<ny;cy++)for(int cx=0;cx<nx;cx++){
    uint32_t r=hs(cx*7919+cy*104729+seed);float r1=(r&1023)/1023.f,r2=((r>>10)&1023)/1023.f,r3=((r>>20)&1023)/1023.f;
    float gx=(float)cx/nx,gy=(float)cy/ny; float th=.05f+.5f*(.62f*gx+.38f*(1-gy))+.12f*r1; float q=(p-th)/.42f;
    if(q>=1)continue; float ox=0,oy=0,al=1; int sz=cs; float ss=sc;
    if(q>0){float e=q*q*(.35f+.65f*q)+.25f*q; ox=-e*(170+230*r2)+sinf(q*6+r3*6)*9*q; oy=-e*(60+260*r3)+e*90*(r1-.3f); al=1-q*q; ss=sc*(1-.62f*q);}
    float px=X+cx*cs*sc+ox,py=Y+cy*cs*sc+oy; 
    if(q<=0){int x0=(int)floorf(px),x1=(int)floorf(X+(cx+1)*cs*sc),y0=(int)floorf(py),y1=(int)floorf(Y+(cy+1)*cs*sc);
      for(int j=y0;j<y1;j++){if(j<0||j>=dh)continue;for(int i=x0;i<x1;i++){if(i<0||i>=dw)continue;int u=C((int)((i-X)/sc),0,sw-1),v=C((int)((j-Y)/sc),0,sh-1);const uint8_t*c=s+(v*sw+u)*4;if(!c[3])continue;uint8_t*t=d+(j*dw+i)*3;int ia=255-c[3];for(int k=0;k<3;k++)t[k]=C(c[k]+d255(t[k]*ia),0,255);}}
    }else{ if(r1<.35f)continue; const uint8_t*c=s+((cy*cs+cs/2)*sw+cx*cs+cs/2)*4; if(c[3]<40)continue; int w=(int)(cs*ss+.8f); if(w<1)w=1; int a=(int)(al*256);
      for(int j=0;j<w;j++)for(int i=0;i<w;i++){int xx=(int)px+i,yy=(int)py+j;if(xx<0||yy<0||xx>=dw||yy>=dh)continue;uint8_t*t=d+(yy*dw+xx)*3;int A=c[3]*a>>8,ia=255-A;for(int k=0;k<3;k++)t[k]=C((c[k]*a>>8)+d255(t[k]*ia),0,255);}
    }}
}
void addc(uint8_t*d,const uint8_t*s,int n){for(int i=0;i<n;i++){int v=d[i]+s[i];d[i]=v>255?255:v;}}
void subc(uint8_t*d,const uint8_t*s,int n,int op){for(int i=0;i<n;i++){int v=d[i]-(s[i]*op>>8);d[i]=v<0?0:v;}}
