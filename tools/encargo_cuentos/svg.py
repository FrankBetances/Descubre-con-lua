import json,sys
def svg(d,esc=6):
    vb=d['vb'];vh=d.get('vh',vb);o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{vb*esc}" height="{vh*esc}" viewBox="0 0 {vb} {vh}">']
    def col(c,a):
        if not c: return f'{a}="none"'
        if len(c)==9: return f'{a}="{c[:7]}" {a}-opacity="{int(c[7:],16)/255:.3f}"'
        return f'{a}="{c}"'
    for f in d['formas']:
        st=col(f.get('f'),'fill')+' '+col(f.get('s'),'stroke')+f' stroke-width="{f.get("sw",0)}" stroke-linecap="round" stroke-linejoin="round"'
        t=f['t']
        if t=='elipse':o.append(f'<ellipse cx="{f["cx"]}" cy="{f["cy"]}" rx="{f["rx"]}" ry="{f["ry"]}" {st}/>')
        elif t=='rrect':o.append(f'<rect x="{f["x"]}" y="{f["y"]}" width="{f["w"]}" height="{f["h"]}" rx="{f.get("r",0)}" {st}/>')
        elif t=='poli':o.append('<polygon points="'+' '.join(f'{a},{b}' for a,b in f['p'])+f'" {st}/>')
        else:o.append(f'<path d="{f["d"]}" {st}/>')
    return '\n'.join(o)+'</svg>'
