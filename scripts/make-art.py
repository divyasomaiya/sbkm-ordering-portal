from pathlib import Path
import random,math
p=Path(__file__).resolve().parents[1]/'public/media';p.mkdir(exist_ok=True)
colors=[('#eadcc4','#bd824d','#75472b'),('#dfcdb0','#b17b42','#6d412a'),('#e7cbb3','#945b36','#643524'),('#e4d2b0','#9e7040','#57422c'),('#e7d5a9','#b76a25','#933728'),('#e9cfb7','#a94c2b','#733b27'),('#e5dbc1','#a5a078','#596344'),('#eee1b5','#c86b2b','#8c3325'),('#e4d8b2','#a7a66b','#8d5238'),('#d5dfc5','#789358','#4b6c45'),('#e3d6be','#b66c45','#a52d36'),('#eee0c9','#bd9d70','#8d664a')]
def bowl(cx,cy,r,palette,seed,kind=0):
 rng=random.Random(seed);bg,c,d=palette; out=[f'<circle cx="{cx+5}" cy="{cy+7}" r="{r+3}" fill="#3c201a" opacity=".13"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#faf1de" stroke="#c1a17d" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="{r*.84}" fill="{c}" opacity=".44"/>'];
 for i in range(int(r*1.5)):
  a=rng.random()*6.283; rr=math.sqrt(rng.random())*r*.72;x=cx+rr*math.cos(a);y=cy+rr*math.sin(a);rx=rng.uniform(r*.035,r*.09);ry=rx*rng.uniform(.4,.75);out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{rng.choice([c,d,bg])}" opacity=".87" transform="rotate({rng.randrange(180)} {x:.1f} {y:.1f})"/>')
 return ''.join(out)
for i,c in enumerate(colors,1):
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 270"><rect width="480" height="270" fill="{c[0]}"/><path d="M0 240L480 20M-20 180L340 0M140 270L480 100" stroke="#ffffff" opacity=".25" stroke-width="2"/>'+bowl(247,139,104,c,i)+f'<circle cx="419" cy="30" r="80" fill="{c[2]}" opacity=".12"/></svg>';(p/f'cat-{i:02d}.svg').write_text(svg)
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 620"><rect width="760" height="620" fill="#673b31"/><path d="M0 80L760 80M0 310L760 310M0 530L760 530" stroke="#a47555" stroke-width="2" opacity=".6"/><path d="M0 0L90 0L750 620H660Z" fill="#8c5541" opacity=".25"/>'
for j,(x,y,r,i) in enumerate([(126,127,115,0),(370,102,100,3),(637,126,110,7),(225,358,144,1),(540,351,132,4),(60,553,96,6),(392,584,107,2),(727,577,100,5)]):svg+=bowl(x,y,r,colors[i],j+30)
(p/'hero.svg').write_text(svg+'</svg>')
