/* Ink-and-wash dish illustrations, generated as SVG.
   Thin black "fineliner" outlines with flat food colour laid slightly off-register underneath.
   Spec per dish: {v: vessel, t: texture, p: piece shape, n: piece count, c: [main, second, accent], g: [garnishes], s: steam} */
(function(){
"use strict";
var INK="#1c1418", SW=1.7;
function rng(seed){ var h=2166136261>>>0; for(var i=0;i<seed.length;i++){h^=seed.charCodeAt(i);h=Math.imul(h,16777619)>>>0} return function(){ h+=0x6D2B79F5; var t=h; t=Math.imul(t^t>>>15,t|1); t^=t+Math.imul(t^t>>>7,t|61); return ((t^t>>>14)>>>0)/4294967296 } }
function f(n){ return Math.round(n*10)/10 }
/* smooth closed path through points (Catmull-Rom -> cubic) */
function closed(pts){
  var n=pts.length, d="M"+f(pts[0][0])+","+f(pts[0][1]);
  for(var i=0;i<n;i++){ var p0=pts[(i-1+n)%n],p1=pts[i],p2=pts[(i+1)%n],p3=pts[(i+2)%n];
    d+="C"+f(p1[0]+(p2[0]-p0[0])/6)+","+f(p1[1]+(p2[1]-p0[1])/6)+" "+f(p2[0]-(p3[0]-p1[0])/6)+","+f(p2[1]-(p3[1]-p1[1])/6)+" "+f(p2[0])+","+f(p2[1]) }
  return d+"Z";
}
function open(pts){
  var n=pts.length, d="M"+f(pts[0][0])+","+f(pts[0][1]);
  for(var i=0;i<n-1;i++){ var p0=pts[Math.max(i-1,0)],p1=pts[i],p2=pts[i+1],p3=pts[Math.min(i+2,n-1)];
    d+="C"+f(p1[0]+(p2[0]-p0[0])/6)+","+f(p1[1]+(p2[1]-p0[1])/6)+" "+f(p2[0]-(p3[0]-p1[0])/6)+","+f(p2[1]-(p3[1]-p1[1])/6)+" "+f(p2[0])+","+f(p2[1]) }
  return d;
}
function ell(R,cx,cy,rx,ry,j,n,rot){ n=n||18; j=j==null?.04:j; rot=rot||0; var pts=[], ph=R()*6.28;
  for(var i=0;i<n;i++){ var a=i/n*6.283+ph, k=1+(R()-.5)*2*j, x=Math.cos(a)*rx*k, y=Math.sin(a)*ry*k;
    pts.push([cx+x*Math.cos(rot)-y*Math.sin(rot), cy+x*Math.sin(rot)+y*Math.cos(rot)]) }
  return closed(pts) }
function arc(R,cx,cy,rx,ry,a0,a1,j,n){ n=n||10; var pts=[]; for(var i=0;i<=n;i++){ var a=a0+(a1-a0)*i/n, k=1+(R()-.5)*2*(j||.02); pts.push([cx+Math.cos(a)*rx*k, cy+Math.sin(a)*ry*k]) } return open(pts) }
function shade(hex,amt){ var c=parseInt(hex.slice(1),16), r=c>>16&255,g=c>>8&255,b=c&255;
  function m(v){ return Math.max(0,Math.min(255,Math.round(amt<0?v*(1+amt):v+(255-v)*amt))) }
  return "#"+((1<<24)+(m(r)<<16)+(m(g)<<8)+m(b)).toString(16).slice(1) }

function Draw(id,spec){
  var R=rng(id), out=[], defs=[], uid="d"+id.replace(/[^a-z0-9]/gi,""), k=0;
  var c=(spec.c&&spec.c.length?spec.c:["#d9a35a"]).slice(); while(c.length<3) c.push(shade(c[c.length-1],-.25));
  function nid(){ return uid+"_"+(k++) }
  /* colour fill laid off-register, then the ink line on top */
  function paint(d,fill,opt){ opt=opt||{}; var dx=opt.dx==null?(R()*3-1):opt.dx, dy=opt.dy==null?(R()*3-.5):opt.dy;
    if(fill) out.push('<path d="'+d+'" fill="'+fill+'" transform="translate('+f(dx)+' '+f(dy)+')"'+(opt.op?' opacity="'+opt.op+'"':'')+'/>');
    if(!opt.noline) out.push('<path d="'+d+'" fill="'+(opt.solid||"none")+'" stroke="'+INK+'" stroke-width="'+(opt.w||SW)+'" stroke-linejoin="round" stroke-linecap="round"/>') }
  function line(d,w,col){ out.push('<path d="'+d+'" fill="none" stroke="'+(col||INK)+'" stroke-width="'+(w||SW)+'" stroke-linecap="round" stroke-linejoin="round"/>') }
  function fillOnly(d,fill,op){ out.push('<path d="'+d+'" fill="'+fill+'"'+(op?' opacity="'+op+'"':'')+'/>') }
  function clip(d){ var i=nid(); defs.push('<clipPath id="'+i+'"><path d="'+d+'"/></clipPath>'); return i }
  function group(cid,fn){ out.push('<g clip-path="url(#'+cid+')">'); fn(); out.push('</g>') }
  function hatch(x0,y0,x1,y1,gap,ang,w){ var s=""; ang=ang||-.9; gap=gap||6;
    for(var x=x0-(y1-y0);x<x1;x+=gap){ var j=(R()-.5)*2; s+="M"+f(x+j)+","+f(y1)+"L"+f(x+(y1-y0)*Math.tan(-ang)/1.6+j)+","+f(y0) }
    line(s,w||.9) }
  function dots(cx,cy,rx,ry,n,r,col){ for(var i=0;i<n;i++){ var a=R()*6.28, d=Math.sqrt(R()); out.push('<circle cx="'+f(cx+Math.cos(a)*rx*d)+'" cy="'+f(cy+Math.sin(a)*ry*d)+'" r="'+f(r*(.6+R()*.7))+'" fill="'+(col||INK)+'"/>') } }

  /* ---------- pieces ---------- */
  function piece(shape,x,y,s,col,rot){
    rot=rot==null?(R()-.5)*.6:rot; var dk=shade(col,-.22);
    switch(shape){
      case "ball": paint(ell(R,x,y,s*.5,s*.46,.05,14),col); line(arc(R,x,y,s*.34,s*.3,3.6,4.6),1.1); hatchSmall(x+s*.1,y+s*.12,s*.3); break;
      case "oval": paint(ell(R,x,y,s*.62,s*.34,.06,16,rot),col); line(arc(R,x,y-s*.02,s*.42,s*.18,3.5,5.2),1.1); break;
      case "patty": paint(ell(R,x,y,s*.55,s*.3,.07,16,rot),col); dots(x,y,s*.4,s*.18,10,1.1,dk); break;
      case "steak": var d=ell(R,x,y,s*.68,s*.4,.1,14,rot); paint(d,col); for(var i=-2;i<=2;i++){ var ox=x+i*s*.2; line("M"+f(ox-s*.12)+","+f(y-s*.2)+"L"+f(ox+s*.12)+","+f(y+s*.18),2.4,shade(col,-.5)) } break;
      case "fillet": var p=[[x-s*.7,y+s*.05],[x-s*.3,y-s*.28],[x+s*.35,y-s*.25],[x+s*.75,y-s*.02],[x+s*.4,y+s*.26],[x-s*.35,y+s*.24]]; paint(closed(p),col); for(var i=0;i<4;i++){ var ox=x-s*.35+i*s*.25; line(open([[ox,y-s*.18],[ox+s*.06,y],[ox,y+s*.18]]),1,shade(col,-.3)) } break;
      case "crescent": var a=[]; for(var i=0;i<=12;i++){ var t=Math.PI*i/12; a.push([x-Math.cos(t)*s*.6, y-Math.sin(t)*s*.42]) } a.push([x+s*.3,y+s*.06],[x-s*.3,y+s*.06]); var d=closed(a); paint(d,col); for(var i=1;i<12;i+=1.5){ var t=Math.PI*i/12; line("M"+f(x-Math.cos(t)*s*.6)+","+f(y-Math.sin(t)*s*.42)+"l"+f(-Math.cos(t)*4)+","+f(-Math.sin(t)*4),1) } break;
      case "roll": paint(closed([[x-s*.62,y-s*.2],[x+s*.5,y-s*.24],[x+s*.66,y],[x+s*.5,y+s*.24],[x-s*.62,y+s*.2],[x-s*.7,y]]),col); paint(ell(R,x+s*.56,y,s*.1,s*.22,.05,10),shade(col,.25)); line(arc(R,x+s*.56,y,s*.05,s*.11,0,5.5),1); line(arc(R,x-s*.1,y-s*.02,s*.45,s*.12,.3,2.8),.9); break;
      case "slice": paint(ell(R,x,y,s*.5,s*.24,.04,14,rot),col); line(ell(R,x,y-1,s*.36,s*.16,.05,12,rot),1,dk); break;
      case "wedge": paint(closed([[x-s*.55,y+s*.2],[x+s*.5,y-s*.3],[x+s*.6,y-s*.1],[x-s*.4,y+s*.32]]),col); break;
      case "triangle": paint(closed([[x-s*.55,y+s*.3],[x,y-s*.38],[x+s*.55,y+s*.3]]),col); dots(x,y+s*.06,s*.25,s*.12,7,1,dk); break;
      case "drumstick": paint(closed([[x-s*.6,y],[x-s*.3,y-s*.32],[x+s*.15,y-s*.18],[x+s*.42,y-s*.06],[x+s*.42,y+s*.06],[x+s*.15,y+s*.18],[x-s*.3,y+s*.32]]),col); paint(ell(R,x+s*.55,y,s*.1,s*.09,.05,8),"#f3ead8"); hatchSmall(x-s*.2,y+s*.1,s*.3); break;
      case "square": paint(closed([[x-s*.4,y-s*.3],[x+s*.42,y-s*.33],[x+s*.45,y+s*.3],[x-s*.43,y+s*.33]]),col); dots(x,y,s*.3,s*.2,6,1.2,dk); break;
      case "cube": var h=s*.4; paint(closed([[x-h,y-h*.6],[x+h*.6,y-h*.8],[x+h,y-h*.2],[x+h*.9,y+h*.8],[x-h*.8,y+h*.9],[x-h*1.05,y+h*.1]]),col); break;
      case "leaf": var p=[[x-s*.65,y],[x-s*.2,y-s*.3],[x+s*.35,y-s*.22],[x+s*.65,y],[x+s*.3,y+s*.22],[x-s*.25,y+s*.26]]; paint(closed(p),col); line(open([[x-s*.6,y],[x,y-s*.02],[x+s*.6,y]]),1); break;
      case "bun": paint(closed([[x-s*.6,y+s*.2],[x-s*.55,y-s*.15],[x-s*.2,y-s*.38],[x+s*.25,y-s*.38],[x+s*.58,y-s*.15],[x+s*.62,y+s*.2]]),col); line(arc(R,x,y+s*.2,s*.6,s*.08,0,3.14),1.2); dots(x,y-s*.15,s*.35,s*.12,8,1,shade(col,-.35)); break;
      case "stack": for(var i=0;i<4;i++){ paint(ell(R,x,y-i*s*.14,s*.62,s*.2,.03,16),i==3?shade(col,.1):col,{dy:1}) } break;
      case "cup": paint(closed([[x-s*.45,y-s*.3],[x+s*.45,y-s*.3],[x+s*.34,y+s*.35],[x-s*.34,y+s*.35]]),col); paint(ell(R,x,y-s*.3,s*.45,s*.1,.03,12),shade(col,.3)); break;
      default: paint(ell(R,x,y,s*.5,s*.38,.12,12,rot),col);
    }
  }
  function hatchSmall(x,y,s){ var d=""; for(var i=0;i<4;i++){ d+="M"+f(x+i*3.2)+","+f(y)+"l"+f(-s*.25)+","+f(s*.25) } line(d,.8) }

  /* lay pieces in an ellipse area, back to front */
  function layPieces(cx,cy,rx,ry,shape,n,size,cols){
    var ps=[]; n=Math.max(1,Math.min(n||3,12));
    if(n==1) ps=[[cx,cy]];
    else { for(var i=0;i<n;i++){ var a=i/n*6.283+R()*.5, r=(n<=4?.45:.62)*(.75+R()*.35); ps.push([cx+Math.cos(a)*rx*r, cy+Math.sin(a)*ry*r]) } if(n>5) ps.push([cx,cy]) }
    ps.sort(function(a,b){return a[1]-b[1]});
    ps.forEach(function(p,i){ piece(shape,p[0],p[1],size*(.9+R()*.2),cols[i%cols.length]) });
  }
  /* surface textures inside a clip */
  function texture(t,cx,cy,rx,ry,base){
    var c0=c[0],c1=c[1],c2=c[2];
    if(t=="liquid"||t=="creamy"){ fillOnly("M0,0H400V300H0Z",c0); fillOnly(ell(R,cx-rx*.25,cy-ry*.2,rx*.5,ry*.35,.1,12),shade(c0,.18),.8);
      if(t=="creamy"){ line(open(spiral(cx+rx*.1,cy,rx*.35,ry*.35)),1.1) }
      else { for(var i=0;i<10;i++){ var a=R()*6.28,d=Math.sqrt(R())*.8; piece("blob",cx+Math.cos(a)*rx*d,cy+Math.sin(a)*ry*d,10+R()*10,i%2?c1:c2) } } }
    else if(t=="noodles"){ fillOnly("M0,0H400V300H0Z",shade(c0,-.1)); var cols=[c0,shade(c0,.15),shade(c0,-.08)];
      for(var i=0;i<26;i++){ var y=cy-ry+R()*ry*2, x=cx-rx+R()*rx*.4, pts=[]; for(var j=0;j<7;j++){ pts.push([x+j*rx*.28, y+Math.sin(j*1.3+R()*2)*ry*.18]) }
        var d=open(pts); out.push('<path d="'+d+'" fill="none" stroke="'+cols[i%3]+'" stroke-width="7" stroke-linecap="round"/>'); line(d,.8) }
      if(c1&&c1!=c0) for(var i=0;i<7;i++){ var a=R()*6.28,d=Math.sqrt(R())*.7; piece("blob",cx+Math.cos(a)*rx*d,cy+Math.sin(a)*ry*d,14+R()*8,i%2?c1:c2) } }
    else if(t=="grains"){ fillOnly("M0,0H400V300H0Z",c0); for(var i=0;i<130;i++){ var a=R()*6.28,d=Math.sqrt(R()), x=cx+Math.cos(a)*rx*d, y=cy+Math.sin(a)*ry*d; out.push('<ellipse cx="'+f(x)+'" cy="'+f(y)+'" rx="3.2" ry="1.7" transform="rotate('+f(R()*180)+' '+f(x)+' '+f(y)+')" fill="'+shade(c0,.35)+'" stroke="'+INK+'" stroke-width=".6"/>') }
      for(var i=0;i<9;i++){ var a=R()*6.28,d=Math.sqrt(R())*.75; piece("blob",cx+Math.cos(a)*rx*d,cy+Math.sin(a)*ry*d,11+R()*7,i%2?c1:c2) } }
    else if(t=="chunks"){ fillOnly("M0,0H400V300H0Z",shade(c0,-.15)); var cols=[c0,c1,c2,shade(c0,.15)]; var pts=[];
      for(var i=0;i<26;i++){ var a=R()*6.28,d=Math.sqrt(R())*.95; pts.push([cx+Math.cos(a)*rx*d, cy+Math.sin(a)*ry*d]) } pts.sort(function(a,b){return a[1]-b[1]});
      pts.forEach(function(p,i){ piece(i%3?"cube":"blob",p[0],p[1],16+R()*12,cols[i%4]) }) }
    else if(t=="leaves"){ fillOnly("M0,0H400V300H0Z",shade(c0,-.2)); var cols=[c0,shade(c0,.2),shade(c0,-.1)], pts=[];
      for(var i=0;i<20;i++){ var a=R()*6.28,d=Math.sqrt(R())*.95; pts.push([cx+Math.cos(a)*rx*d, cy+Math.sin(a)*ry*d]) } pts.sort(function(a,b){return a[1]-b[1]});
      pts.forEach(function(p,i){ piece("leaf",p[0],p[1],34+R()*16,cols[i%3]) });
      for(var i=0;i<9;i++){ var a=R()*6.28,d=Math.sqrt(R())*.7; piece(i%2?"cube":"ball",cx+Math.cos(a)*rx*d,cy+Math.sin(a)*ry*d,15+R()*6,i%2?c1:c2) } }
    else if(t=="crumb"){ fillOnly("M0,0H400V300H0Z",c0); for(var i=0;i<10;i++){ var a=R()*6.28,d=Math.sqrt(R())*.9; fillOnly(ell(R,cx+Math.cos(a)*rx*d,cy+Math.sin(a)*ry*d,8+R()*14,5+R()*8,.2,9),shade(c0,-.22),.85) }
      dots(cx,cy,rx,ry,60,1.1,shade(c0,-.45)); if(c1) for(var i=0;i<6;i++){ var a=R()*6.28,d=Math.sqrt(R())*.6; piece("blob",cx+Math.cos(a)*rx*d,cy+Math.sin(a)*ry*d,10+R()*6,c1) } }
    else { fillOnly("M0,0H400V300H0Z",c0); fillOnly(ell(R,cx-rx*.2,cy-ry*.2,rx*.45,ry*.35,.15,10),shade(c0,.2),.7); }
  }
  function spiral(cx,cy,rx,ry){ var p=[]; for(var i=0;i<24;i++){ var a=i*.55, r=1-i/26; p.push([cx+Math.cos(a)*rx*r, cy+Math.sin(a)*ry*r]) } return p }

  /* ---------- garnishes ---------- */
  function garnish(g,x,y,sc){
    sc=sc||1;
    switch(g){
      case "herb": for(var i=0;i<5;i++){ var a=R()*6.28, xx=x+Math.cos(a)*40*sc*R(), yy=y+Math.sin(a)*14*sc*R(); piece("leaf",xx,yy,13*sc,i%2?"#4f8a3a":"#6ea544") } break;
      case "dill": var d=""; for(var i=0;i<6;i++){ var xx=x+(R()-.5)*60*sc, yy=y+(R()-.5)*18*sc; d+="M"+f(xx)+","+f(yy); for(var j=0;j<4;j++) d+="M"+f(xx)+","+f(yy)+"l"+f((R()-.5)*14)+","+f(-4-R()*6) } line(d,1.6,"#4d8a3c"); line(d,.5); break;
      case "dollop": paint(ell(R,x,y,24*sc,13*sc,.12,12),"#fbf8f1"); line(arc(R,x+2,y-2,11*sc,5*sc,3.4,5.8),1); break;
      case "cream": for(var i=0;i<3;i++) paint(ell(R,x,y-i*8*sc,(20-i*6)*sc,(9-i*2)*sc,.08,12),"#fffaf2"); line("M"+f(x)+","+f(y-26*sc)+"q3,-6 -1,-9",1.2); break;
      case "lemon": paint(closed([[x-18*sc,y+6*sc],[x+16*sc,y-10*sc],[x+20*sc,y+2*sc],[x,y+12*sc]]),"#f2d33c"); line(open([[x-12*sc,y+6*sc],[x+15*sc,y-4*sc]]),.9); break;
      case "egg": paint(ell(R,x,y,20*sc,13*sc,.05,14),"#fbf8f0"); paint(ell(R,x+1,y,9*sc,7*sc,.06,10),"#f0b323"); break;
      case "cheese": for(var i=0;i<16;i++){ var xx=x+(R()-.5)*70*sc, yy=y+(R()-.5)*24*sc; out.push('<path d="M'+f(xx)+","+f(yy)+'q4,-3 8,0" stroke="#f3dc8a" stroke-width="3.2" fill="none" stroke-linecap="round"/>'); line('M'+f(xx)+","+f(yy)+'q4,-3 8,0',.6) } break;
      case "berries": for(var i=0;i<5;i++){ var xx=x+(R()-.5)*50*sc, yy=y+(R()-.5)*16*sc; paint(ell(R,xx,yy,7*sc,6.5*sc,.05,9),i%2?"#c42a3c":"#3b3b7a"); out.push('<circle cx="'+f(xx-2)+'" cy="'+f(yy-2)+'" r="1.4" fill="#fff"/>') } break;
      case "powder": dots(x,y,60*sc,22*sc,40,1.1,"#ffffff"); break;
      case "nuts": for(var i=0;i<6;i++) piece("blob",x+(R()-.5)*55*sc,y+(R()-.5)*18*sc,9*sc,"#b07a3c"); break;
      case "chili": for(var i=0;i<4;i++) piece("blob",x+(R()-.5)*50*sc,y+(R()-.5)*16*sc,7*sc,"#d43a24"); break;
      case "mint": for(var i=0;i<3;i++) piece("leaf",x+(R()-.5)*20*sc,y+(R()-.5)*10*sc,16*sc,"#5fa84d"); break;
      case "sauce": out.push('<path d="'+open([[x-50*sc,y],[x-20*sc,y-6*sc],[x+10*sc,y+4*sc],[x+45*sc,y-4*sc]])+'" stroke="'+c[2]+'" stroke-width="6" fill="none" stroke-linecap="round"/>'); line(open([[x-50*sc,y],[x-20*sc,y-6*sc],[x+10*sc,y+4*sc],[x+45*sc,y-4*sc]]),.8); break;
      case "bread": paint(closed([[x-26,y-14],[x+20,y-18],[x+30,y+8],[x-22,y+14]]),"#e7c48d"); line(closed([[x-20,y-9],[x+16,y-12],[x+23,y+5],[x-17,y+9]]),.8); break;
      case "onion": for(var i=0;i<5;i++){ var xx=x+(R()-.5)*50*sc, yy=y+(R()-.5)*14*sc; out.push('<path d="'+arc(R,xx,yy,7,4,0,6)+'" stroke="#d9b6d9" stroke-width="3" fill="none"/>'); line(arc(R,xx,yy,7,4,0,6),.6) } break;
    }
  }

  /* ---------- vessels ---------- */
  var v=spec.v||"plate", t=spec.t||"", pc=spec.p||"", n=spec.n||0, G=spec.g||[];
  var pieceCols=[c[0],shade(c[0],.12),shade(c[0],-.08)];
  if(v=="bowl"||v=="soup"){
    var cx=200,cy=128,rx=148,ry=46;
    out.push('<ellipse cx="203" cy="262" rx="120" ry="14" fill="'+INK+'" opacity=".08"/>');
    var body="M"+(cx-rx)+","+cy+" C"+(cx-rx+8)+",232 "+(cx-70)+",256 "+cx+",256 C"+(cx+70)+",256 "+(cx+rx-8)+",232 "+(cx+rx)+","+cy+"Z";
    paint(body,"#f7f2ee",{dx:0,dy:0}); var bc=clip(body); group(bc,function(){ hatch(250,150,360,260,7,-.8,.8) });
    line(arc(R,cx,cy+60,rx*.82,40,.35,2.8,.01,12),1.1,spec.bowl||"#c9475f");
    paint(ell(R,cx,cy,rx,ry,.012,28),"#fbf8f5",{dx:0,dy:0});
    var inner=ell(R,cx,cy+3,rx-12,ry-9,.015,26); var ic=clip(inner);
    group(ic,function(){ texture(t||"liquid",cx,cy+3,rx-12,ry-9); if(pc) layPieces(cx,cy+2,rx-50,ry-20,pc,n||3,34,pieceCols) });
    line(inner,1.2);
    G.forEach(function(g,i){ garnish(g,cx-40+i*42,cy+(i%2?-6:4),.8) });
  }
  else if(v=="plate"){
    var cx=200,cy=178,rx=178,ry=78;
    out.push('<ellipse cx="206" cy="'+(cy+16)+'" rx="'+rx+'" ry="'+ry+'" fill="'+INK+'" opacity=".08"/>');
    paint(ell(R,cx,cy,rx,ry,.01,30),"#fbf8f5",{dx:0,dy:0}); line(ell(R,cx,cy+2,rx-34,ry-17,.015,26),1);
    if(t){ var bed=ell(R,cx,cy,rx-70,ry-36,.12,16); paint(bed,c[1]); var bcl=clip(bed); group(bcl,function(){ texture(t,cx,cy,rx-70,ry-36) }); line(bed,1.2) }
    if(pc){ var nn=n||3, sz=(pc=="steak"||pc=="fillet")?(nn<=1?170:120):(pc=="stack"?140:(nn<=1?130:nn<=3?100:nn<=5?80:64));
      layPieces(cx+(t?14:0),cy-(t?18:10),(t?rx-105:rx-95)*(nn<=1?0:1),(t?ry-52:ry-44)*(nn<=1?0:1),pc,nn,sz,pieceCols) }
    G.forEach(function(g,i){ garnish(g,cx-70+i*70,cy-34+(i%2?20:0),1.3) });
  }
  else if(v=="skillet"){
    var cx=180,cy=160,rx=150,ry=62;
    out.push('<ellipse cx="186" cy="'+(cy+26)+'" rx="150" ry="58" fill="'+INK+'" opacity=".08"/>');
    paint(closed([[cx+rx-10,cy-6],[cx+rx+70,cy-30],[cx+rx+78,cy-18],[cx+rx-4,cy+10]]),"#3a3335");
    paint(ell(R,cx,cy+8,rx,ry,.01,28),"#3a3335",{dx:0,dy:0}); paint(ell(R,cx,cy,rx,ry,.01,28),"#57504f",{dx:0,dy:0});
    var inner=ell(R,cx,cy+2,rx-12,ry-8,.015,26), ic=clip(inner);
    group(ic,function(){ if(t) texture(t,cx,cy+2,rx-12,ry-8); else { fillOnly("M0,0H400V300H0Z","#4a4446"); fillOnly(ell(R,cx-30,cy-14,rx*.6,ry*.4,.1,12),"#5d5658",.8) } if(pc){ var nn=n||3; layPieces(cx,cy,(rx-62)*(nn<=1?0:1),(ry-28)*(nn<=1?0:1),pc,nn,pc=="stack"?120:(nn<=2?100:nn<=4?78:62),pieceCols) } });
    line(inner,1.2); G.forEach(function(g,i){ garnish(g,cx-40+i*45,cy-8,.85) });
  }
  else if(v=="dish"){
    var x0=70,x1=330,y0=110,y1=180,dp=46;
    out.push('<ellipse cx="205" cy="242" rx="170" ry="22" fill="'+INK+'" opacity=".08"/>');
    var top=closed([[x0,y0],[x1,y0],[x1+40,y1],[x0-40,y1]]);
    paint("M"+(x0-40)+","+y1+"L"+(x1+40)+","+y1+"L"+(x1+30)+","+(y1+dp)+"L"+(x0-30)+","+(y1+dp)+"Z",spec.bowl||"#f1e7dc",{dx:0,dy:0});
    paint("M"+(x0-56)+","+(y1-8)+"h18v14h-18z",spec.bowl||"#f1e7dc"); paint("M"+(x1+38)+","+(y1-8)+"h18v14h-18z",spec.bowl||"#f1e7dc");
    paint(top,"#f7f1ea",{dx:0,dy:0});
    var inner=closed([[x0+10,y0+8],[x1-10,y0+8],[x1+26,y1-8],[x0-26,y1-8]]), ic=clip(inner);
    group(ic,function(){ texture(t||"crumb",200,(y0+y1)/2,180,40); if(pc) layPieces(200,(y0+y1)/2+2,125,18,pc,n||4,64,pieceCols) });
    line(inner,1.2); var hb=clip("M"+(x0-40)+","+y1+"L"+(x1+40)+","+y1+"L"+(x1+30)+","+(y1+dp)+"L"+(x0-30)+","+(y1+dp)+"Z"); group(hb,function(){ hatch(250,y1,380,y1+dp,7,-.8,.8) });
    G.forEach(function(g,i){ garnish(g,150+i*55,(y0+y1)/2-4,.85) });
  }
  else if(v=="board"){
    out.push('<ellipse cx="205" cy="246" rx="175" ry="20" fill="'+INK+'" opacity=".08"/>');
    var b=closed([[40,150],[330,112],[372,190],[70,236]]);
    paint("M70,236 L372,190 L372,202 L72,248Z","#a66f3d",{dx:0,dy:0}); paint(b,"#d7a66b",{dx:0,dy:0});
    line(open([[90,170],[200,156],[330,140]]),.7,"#9c6a3a"); line(open([[100,205],[230,186],[345,172]]),.7,"#9c6a3a");
    paint(ell(R,355,142,8,6,.1,8),"#f7f2ee");
    if(pc){ var nn=n||4; layPieces(205,170,120*(nn<=1?0:1),26*(nn<=1?0:1),pc,nn,nn<=2?110:nn<=4?84:66,pieceCols) }
    G.forEach(function(g,i){ garnish(g,130+i*70,190,.85) });
  }
  else if(v=="glass"||v=="tall"){
    var tx=200, top=58, bot=262, rt=58, rb=44, lv=spec.lv||92;
    out.push('<ellipse cx="206" cy="266" rx="70" ry="10" fill="'+INK+'" opacity=".09"/>');
    var gl="M"+(tx-rt)+","+top+" L"+(tx-rb)+","+bot+" Q"+tx+","+(bot+12)+" "+(tx+rb)+","+bot+" L"+(tx+rt)+","+top;
    var liq="M"+(tx-rt+(rt-rb)*(lv-top)/(bot-top)+3)+","+lv+" L"+(tx-rb+3)+","+(bot-2)+" Q"+tx+","+(bot+9)+" "+(tx+rb-3)+","+(bot-2)+" L"+(tx+rt-(rt-rb)*(lv-top)/(bot-top)-3)+","+lv+"Z";
    if(spec.straw!==false) { line("M"+(tx+16)+","+(lv+70)+" L"+(tx+48)+","+(top-38)+" l18,-6",5.5,"#e85a7d"); }
    fillOnly(liq,c[0],.95); var lc=clip(liq); group(lc,function(){ if(t=="layers"){ fillOnly("M0,"+(lv+90)+"H400V300H0Z",c[1]) } fillOnly("M"+(tx-60)+","+lv+"h28v200h-28z","#fff",.22); if(t=="bits") for(var i=0;i<9;i++) piece("blob",tx-30+R()*60,lv+20+R()*130,10+R()*6,i%2?c[1]:c[2]); if(t=="ice") for(var i=0;i<5;i++){ var x=tx-28+R()*50,y=lv+6+R()*90; out.push('<path d="'+closed([[x-12,y-10],[x+11,y-12],[x+13,y+10],[x-11,y+12]])+'" fill="#ffffff" fill-opacity=".45" stroke="'+INK+'" stroke-width=".9"/>') } });
    paint(ell(R,tx,lv,rt-(rt-rb)*(lv-top)/(bot-top)-3,9,.03,14),shade(c[0],.18),{dx:0,dy:0});
    line(gl,1.6); line(ell(R,tx,top,rt,11,.01,20),1.6);
    if(spec.straw!==false) line("M"+(tx+16)+","+(lv+70)+" L"+(tx+48)+","+(top-38)+" l18,-6",1.2);
    G.forEach(function(g,i){ if(g=="lemon"){ paint(ell(R,tx-rt+6,top+4,20,20,.03,14),"#f2d33c"); line(ell(R,tx-rt+6,top+4,14,14,.05,12),.8) } else if(g=="mint"||g=="berries") garnish(g,tx-10,lv-6,.8); else if(g=="cream") garnish(g,tx,lv-4,1.3) });
  }
  else if(v=="mug"){
    out.push('<ellipse cx="206" cy="250" rx="130" ry="20" fill="'+INK+'" opacity=".08"/>');
    paint(ell(R,200,238,128,30,.01,26),"#f7f2ee",{dx:0,dy:0}); line(ell(R,200,236,70,14,.02,16),1);
    paint("M"+(253)+",120 c48,-6 52,72 -2,74 l0,-14 c30,0 28,-46 2,-44z",spec.bowl||"#d85a74");
    var body="M118,105 L130,225 Q200,248 270,225 L282,105Z"; paint(body,spec.bowl||"#d85a74",{dx:0,dy:0}); var bc=clip(body); group(bc,function(){ hatch(230,110,300,240,7,-.8,.8) });
    paint(ell(R,200,105,82,18,.01,22),"#f7f2ee",{dx:0,dy:0}); var ic=clip(ell(R,200,107,74,13,.01,20)); group(ic,function(){ fillOnly("M0,0H400V300H0Z",c[0]); line(open(spiral(205,108,30,8)),1,shade(c[0],.4)) }); line(ell(R,200,107,74,13,.01,20),1);
    G.forEach(function(g){ if(g=="cream") garnish("cream",200,100,1.3); if(g=="powder") dots(200,106,50,8,20,1.2,shade(c[0],-.4)) });
  }
  else if(v=="cake"){
    out.push('<ellipse cx="206" cy="252" rx="150" ry="24" fill="'+INK+'" opacity=".08"/>');
    paint(ell(R,200,232,160,36,.01,26),"#fbf8f5",{dx:0,dy:0}); line(ell(R,200,232,118,24,.02,20),1);
    var A=[110,118],B=[310,150],C=[255,90],h=92;
    var front="M"+A[0]+","+A[1]+" L"+B[0]+","+B[1]+" L"+B[0]+","+(B[1]+h)+" L"+A[0]+","+(A[1]+h)+"Z";
    var side="M"+B[0]+","+B[1]+" L"+C[0]+","+C[1]+" L"+C[0]+","+(C[1]+h)+" L"+B[0]+","+(B[1]+h)+"Z";
    fillOnly(side,shade(c[0],-.18)); var fc=clip(front);
    group(fc,function(){ fillOnly("M0,0H400V300H0Z",c[0]); var L=spec.n||3; for(var i=1;i<L;i++){ var y=i*h/L; fillOnly("M"+A[0]+","+(A[1]+y-5)+" L"+B[0]+","+(B[1]+y-5)+" v10 L"+A[0]+","+(A[1]+y+5)+"Z",c[1]) } dots(210,170,90,40,50,.9,shade(c[0],-.35)) });
    line(front,1.6); line(side,1.6);
    for(var i=1;i<(spec.n||3);i++){ var y=i*h/(spec.n||3); line("M"+A[0]+","+(A[1]+y-5)+" L"+B[0]+","+(B[1]+y-5)+" M"+A[0]+","+(A[1]+y+5)+" L"+B[0]+","+(B[1]+y+5),.8) }
    var topd="M"+A[0]+","+A[1]+" L"+B[0]+","+B[1]+" L"+C[0]+","+C[1]+"Z"; paint(topd,c[2]);
    if(spec.drip!==false){ var d="M"+A[0]+","+A[1]; for(var i=1;i<=8;i++){ var x=A[0]+(B[0]-A[0])*i/8, y=A[1]+(B[1]-A[1])*i/8; d+=" L"+f(x-6)+","+f(y-(i/8)*0)+" q3,"+f(8+R()*12)+" 6,0" } d+=" L"+B[0]+","+B[1]; paint(d+" L"+A[0]+","+A[1]+"Z",c[2],{noline:true}); line(d,1.2) }
    G.forEach(function(g,i){ garnish(g,232+i*14,108-i*4,.6) });
  }
  else if(v=="pie"){
    var cx=200,cy=160,rx=165,ry=66;
    out.push('<ellipse cx="206" cy="'+(cy+28)+'" rx="160" ry="44" fill="'+INK+'" opacity=".08"/>');
    paint("M"+(cx-rx)+","+cy+" L"+(cx-rx+8)+","+(cy+22)+" Q"+cx+","+(cy+ry+40)+" "+(cx+rx-8)+","+(cy+22)+" L"+(cx+rx)+","+cy+"Z",shade(c[1],-.1),{dx:0,dy:0});
    paint(ell(R,cx,cy,rx,ry,.015,30),c[1],{dx:0,dy:0});
    var inner=ell(R,cx,cy,rx-22,ry-12,.02,26), ic=clip(inner);
    group(ic,function(){ texture(t||"plain",cx,cy,rx-22,ry-12); if(pc) layPieces(cx,cy,rx-60,ry-30,pc,n||8,30,[c[0],shade(c[0],.15)]);
      if(spec.lattice){ for(var i=-4;i<=4;i++){ var x=cx+i*32; out.push('<path d="M'+(x-30)+','+(cy-ry)+' L'+(x+30)+','+(cy+ry)+'" stroke="'+c[1]+'" stroke-width="12"/><path d="M'+(x+30)+','+(cy-ry)+' L'+(x-30)+','+(cy+ry)+'" stroke="'+c[1]+'" stroke-width="12"/>'); line('M'+(x-30)+','+(cy-ry)+' L'+(x+30)+','+(cy+ry)+'M'+(x+30)+','+(cy-ry)+' L'+(x-30)+','+(cy+ry),.7) } } });
    line(inner,1.2); var d=""; for(var i=0;i<28;i++){ var a=i/28*6.283; d+="M"+f(cx+Math.cos(a)*(rx-11))+","+f(cy+Math.sin(a)*(ry-6))+"l"+f(Math.cos(a)*7)+","+f(Math.sin(a)*4) } line(d,.9);
    line("M"+cx+","+cy+" L"+(cx+rx-20)+","+(cy+18)+" M"+cx+","+cy+" L"+(cx+40)+","+(cy+ry-8),1.1);
    G.forEach(function(g,i){ garnish(g,cx-50+i*50,cy-10,.8) });
  }
  else if(v=="loaf"){
    out.push('<ellipse cx="206" cy="236" rx="160" ry="22" fill="'+INK+'" opacity=".08"/>');
    var b=closed([[48,214],[56,150],[110,98],[210,84],[300,96],[350,142],[356,212]]); paint(b,c[0]);
    var bc=clip(b); group(bc,function(){ fillOnly(ell(R,170,120,90,24,.2,12),shade(c[0],.2),.7); hatch(270,150,380,230,7,-.8,.8); for(var i=0;i<(spec.n||4);i++){ var x=110+i*48; paint(open([[x,112+i*2],[x+30,104],[x+44,126]]),shade(c[0],.35),{dx:0,dy:2}) } if(t=="crumb") dots(200,130,120,40,50,1.1,shade(c[0],-.45)) });
    line(open([[50,214],[356,212]]),1.4);
    G.forEach(function(g,i){ garnish(g,120+i*80,120,.8) });
  }
  else if(v=="jar"||v=="cup"){
    var big=v=="jar";
    out.push('<ellipse cx="206" cy="262" rx="'+(big?90:110)+'" ry="12" fill="'+INK+'" opacity=".09"/>');
    var top=big?70:110, rx=big?72:92, body=big?"M128,"+(top+18)+" Q120,250 140,258 L260,258 Q280,250 272,"+(top+18)+"Z":"M"+(200-rx)+","+top+" Q"+(200-rx+10)+",250 200,258 Q"+(200+rx-10)+",250 "+(200+rx)+","+top+"Z";
    var bc=clip(body); fillOnly(body,"#eef3f2"); group(bc,function(){ var L=t=="layers"?3:1; for(var i=0;i<L;i++){ fillOnly("M0,"+(top+20+i*(200-top)/L*1.1)+"H400V300H0Z",i%2?c[1]:(i==2?c[2]:c[0])) } fillOnly("M"+(200-rx+8)+","+top+"h20v200h-20z","#fff",.3); if(t=="bits") for(var i=0;i<10;i++) piece("blob",200+(R()-.5)*rx*1.4,top+50+R()*170,12,i%2?c[1]:c[2]) });
    line(body,1.6); if(big){ paint("M124,"+(top)+" h152 v20 h-152z","#c8cfd0"); line("M120,"+(top+20)+" h160",1.2) } else line(ell(R,200,top,rx,14,.01,22),1.6);
    G.forEach(function(g,i){ garnish(g,200+(i-1)*30,top-4,.8) });
  }
  /* steam */
  if(spec.s){ var sx=[170,200,230], d=""; sx.forEach(function(x){ d+=open([[x,v=="mug"?80:60],[x-8,v=="mug"?62:42],[x+6,v=="mug"?46:26],[x-4,v=="mug"?30:10]]) }); line(d,1.1,"#8b7d84") }
  return '<svg viewBox="0 0 400 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-hidden="true"><defs>'+defs.join("")+'</defs>'+out.join("")+'</svg>';
}
window.DishArt = Draw;
})();
