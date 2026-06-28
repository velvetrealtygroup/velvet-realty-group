import base64
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
def uri(p,m="image/png"): return f"data:{m};base64,{b64(p)}"
bg=uri("assets/source/flyer-original.png")
qr=uri("assets/qr.png")
lora=b64("assets/fonts/Lora-Regular.ttf"); lorab=b64("assets/fonts/Lora-Bold.ttf"); outfit=b64("assets/fonts/Outfit-Regular.ttf")
CREAM="#f3efe4"; BODYC="#ece7d8"
body=[
 "As a heartfelt thank you for your service, we’re offering 10% of our",
 "commission back to all military members and first responders when you",
 "close on your home with us. Whether you’re active duty, retired, a veteran,",
 "firefighter, police officer, or EMT, this is our way of showing appreciation for",
 "your dedication and sacrifice.",
]
by0=235; bstep=37.0; BW=922; bx=64
btext="".join(
 f'<text x="{bx}" y="{by0+i*bstep:.0f}" class="body" font-size="22.5"'
 + (f' textLength="{BW}" lengthAdjust="spacingAndGlyphs"' if i<len(body)-1 else '')
 + f'>{l}</text>\n' for i,l in enumerate(body))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1050" height="600" viewBox="0 0 1050 600">
 <defs>
  <style>
   @font-face{{font-family:'Lora';font-weight:400;src:url(data:font/ttf;base64,{lora}) format('truetype');}}
   @font-face{{font-family:'Lora';font-weight:700;src:url(data:font/ttf;base64,{lorab}) format('truetype');}}
   @font-face{{font-family:'Outfit';font-weight:400;src:url(data:font/ttf;base64,{outfit}) format('truetype');}}
   .title{{font-family:'Lora',serif;font-weight:700;fill:{CREAM};}}
   .body{{font-family:'Lora',serif;font-weight:400;fill:{BODYC};}}
   .lpt{{font-family:'Outfit',sans-serif;font-weight:400;fill:#ffffff;}}
   .lptsub{{font-family:'Outfit',sans-serif;font-weight:400;fill:#ffffff;letter-spacing:4.5px;}}
  </style>
  <linearGradient id="scrim" x1="0" y1="0" x2="0" y2="1">
   <stop offset="0" stop-color="#0c1118" stop-opacity="0.62"/>
   <stop offset="0.55" stop-color="#0c1118" stop-opacity="0.66"/>
   <stop offset="1" stop-color="#0c1118" stop-opacity="0.42"/>
  </linearGradient>
  <linearGradient id="band" x1="0" y1="0" x2="0" y2="1">
   <stop offset="0" stop-color="#080b11" stop-opacity="0"/>
   <stop offset="0.045" stop-color="#080b11" stop-opacity="0.985"/>
   <stop offset="0.93" stop-color="#080b11" stop-opacity="0.985"/>
   <stop offset="1" stop-color="#080b11" stop-opacity="0"/>
  </linearGradient>
 </defs>
 <image xlink:href="{bg}" x="0" y="0" width="1050" height="600"/>
 <rect width="1050" height="600" fill="url(#scrim)"/>
 <rect x="0" y="20" width="1050" height="410" fill="url(#band)"/>
 <text x="520" y="118" text-anchor="middle" class="title" font-size="39">Helping Our Heroes Build Their Future,</text>
 <text x="520" y="165" text-anchor="middle" class="title" font-size="39">One Home at a Time</text>
 {btext}
 <!-- sharp QR with white quiet-zone -->
 <rect x="450" y="394" width="150" height="150" rx="6" fill="#ffffff"/>
 <image xlink:href="{qr}" x="458" y="402" width="134" height="134"/>
 <!-- LPT realty wordmark (vector) -->
 <text x="998" y="538" text-anchor="end" class="lpt" font-size="60">lpt realty</text>
 <text x="996" y="560" text-anchor="end" class="lptsub" font-size="13">REAL ESTATE REIMAGINED</text>
</svg>'''
open("flyer.svg","w").write(svg)
import cairosvg
cairosvg.svg2pdf(url="flyer.svg",write_to="flyer.pdf")
cairosvg.svg2png(url="flyer.svg",write_to="flyer.png",output_width=2100)
print("wrote flyer.svg/pdf/png")
