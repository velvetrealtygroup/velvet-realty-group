import base64, re
def b64(path):
    return base64.b64encode(open(path,'rb').read()).decode()
def datauri(path,mime):
    return f"data:{mime};base64,{b64(path)}"

# --- logo inline ---
logo=open("assets/logo_velvet.svg").read()
vb=re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+)"',logo).groups()
lx,ly,lw,lh=map(float,vb)
logo_paths="\n".join(re.findall(r'<path[^>]*?/>',logo))
# place logo into rect
LX,LY,LW = 654,54,366
s=LW/lw; LH=lh*s
tx=LX-lx*s; ty=LY-ly*s
logo_group=f'<g transform="translate({tx:.3f},{ty:.3f}) scale({s:.5f})">\n{logo_paths}\n</g>'

photo=datauri("assets/card_photo.png","image/png")
swoosh=datauri("assets/card_swoosh.png","image/png")
lora=b64("assets/fonts/Lora-Regular.ttf")
lorab=b64("assets/fonts/Lora-Bold.ttf")

cx,cy,R=295,285,344
TC=845  # text center x
NAVY="#1f2c33"; INK="#2c2c2c"; SUB="#4c4c4c"; GOLD="#C8A23A"

svg=f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1050" height="600" viewBox="0 0 1050 600">
  <defs>
    <style>
      @font-face{{font-family:'Lora';font-style:normal;font-weight:400;src:url(data:font/ttf;base64,{lora}) format('truetype');}}
      @font-face{{font-family:'Lora';font-style:normal;font-weight:700;src:url(data:font/ttf;base64,{lorab}) format('truetype');}}
      .name{{font-family:'Lora',serif;font-weight:700;fill:{INK};}}
      .sub{{font-family:'Lora',serif;font-weight:400;fill:{SUB};letter-spacing:2px;}}
      .nmls{{font-family:'Lora',serif;font-weight:700;fill:{NAVY};letter-spacing:1.2px;}}
      .contact{{font-family:'Lora',serif;font-weight:400;fill:{INK};}}
    </style>
    <clipPath id="photoClip"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>
  </defs>

  <rect width="1050" height="600" fill="#ffffff"/>

  <!-- people photo clipped to disk -->
  <image xlink:href="{photo}" x="0" y="0" width="645" height="600" clip-path="url(#photoClip)" preserveAspectRatio="xMidYMid slice"/>
  <!-- navy ring frame -->
  <circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{NAVY}" stroke-width="7"/>
  <!-- wireframe swoosh accent -->
  <image xlink:href="{swoosh}" x="466" y="0" width="214" height="300" opacity="0.92"/>

  <!-- Velvet Realty Group logo (vector) -->
  {logo_group}

  <!-- contact block -->
  <text x="{TC}" y="372" text-anchor="middle" class="name" font-size="32">Jonathan &amp; Naomi Morris</text>
  <text x="{TC}" y="401" text-anchor="middle" class="sub" font-size="16.5">REALTOR®, GRI</text>
  <text x="{TC}" y="427" text-anchor="middle" class="nmls" font-size="15">NMLS #2792614</text>

  <text x="{TC}" y="474" text-anchor="middle" class="contact" font-size="21">Office - 210-880-4519</text>
  <text x="{TC}" y="510" text-anchor="middle" class="contact" font-size="21">www.velvetrealtygroup.com</text>
  <text x="{TC}" y="546" text-anchor="middle" class="contact" font-size="21">info@velvetrealtygroup.com</text>
</svg>'''
open("business-card.svg","w").write(svg)
print("wrote business-card.svg", len(svg),"bytes")
import cairosvg
cairosvg.svg2pdf(url="business-card.svg",write_to="business-card.pdf")
cairosvg.svg2png(url="business-card.svg",write_to="business-card.png",output_width=2100)
print("wrote business-card.svg/pdf/png")
