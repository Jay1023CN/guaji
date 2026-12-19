"""Render README art from the shipped sprite sheet and offline app.

Requires Python 3, Pillow, Playwright, Chromium, ffmpeg and Noto Sans CJK SC.
Run python3 offline.py first, then python3 tools/pond.py.
"""
from base64 import b64encode
from pathlib import Path
from tempfile import TemporaryDirectory
from math import cos, sin, pi
from shutil import which
from subprocess import run

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/pond'
OUT.mkdir(exist_ok=True)
SHEET = b64encode((ROOT / 'dist/spritesheet.webp').read_bytes()).decode()
INK, SKY, MILK, WATER, LEAF, PINK = '#244c3e', '#bce6ea', '#fff9df', '#91d4ca', '#a7ce57', '#f78893'


def scene(width, height, content):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}"
        font-family="Noto Sans CJK SC,sans-serif" fill="{INK}">
        <defs>
          <linearGradient id="sky" x2="0" y2="1"><stop stop-color="{SKY}"/><stop offset="1" stop-color="{MILK}"/></linearGradient>
          <linearGradient id="water" x2="0" y2="1"><stop stop-color="#d4eee3"/><stop offset="1" stop-color="{WATER}"/></linearGradient>
          <g id="pad">
            <ellipse rx="150" ry="32" cy="17" fill="#498878" opacity=".25"/>
            <ellipse rx="150" ry="32" cy="7" fill="#668e42"/>
            <ellipse rx="150" ry="32" fill="{LEAF}"/>
            <path d="M-149 -1Q-120 -40 100 -23Q-65 -30 -149 -1" fill="#dcec90"/>
            <path d="M25 4L136 -14L148 -5Z" fill="#759f43"/>
          </g>
          <g id="bloom">
            <path d="M0 1Q-34 -22 0 -61Q34 -22 0 1" fill="#fff5dd"/>
            <path d="M0 1Q-35 5 -45 -38Q-5 -32 0 1Q5 -32 45 -38Q35 5 0 1" fill="#ffb6b4"/>
            <path d="M0 1Q-43 11 -57 -16Q-23 -20 0 1Q23 -20 57 -16Q43 11 0 1" fill="{PINK}"/>
            <circle cy="-6" r="8" fill="#ffd66d"/>
          </g>
          <g id="reed">
            <path d="M0 0Q-2 -75 -88 -152Q-30 -64 -27 0M0 0Q13 -124 74 -169Q36 -102 30 0" fill="#438878"/>
            <path d="M0 0L-19 -175" stroke="{INK}" stroke-width="7"/>
            <path d="M-19 -175L-25 -225" stroke="#98634a" stroke-width="20" stroke-linecap="round"/>
          </g>
          <g id="glint" fill="#fff"><path d="M0 -18Q2 -2 14 0Q2 2 0 18Q-2 2 -14 0Q-2 -2 0 -18"/></g>
        </defs>{content}</svg>'''


def pose(row, col, x, y, width):
    return f'''<svg x="{x}" y="{y}" width="{width}" height="{width*208/192}"
        viewBox="{192*col} {208*row} 192 208" overflow="hidden">
        <image width="1536" height="2288" href="data:image/webp;base64,{SHEET}"/></svg>'''


def banner(row, col):
    return scene(1600, 596, f'''
    <rect width="1600" height="430" fill="url(#sky)"/>
    <circle cx="1397" cy="156" r="102" fill="{MILK}"/>
    <path fill="#fffef2" d="M-10 148Q60 140 87 84Q133 8 245 89Q342 61 394 142Z
        M815 103Q876 95 890 61Q933 4 1013 74Q1063 62 1105 98Z" opacity=".68"/>
    <path fill="#b9dccc" d="M0 335Q140 283 321 367T705 375T1029 325T1600 236V440H0Z"/>
    <path fill="#84bfad" d="M0 336Q165 332 256 415H0M1167 425Q1488 255 1600 303V425Z"/>
    <rect y="410" width="1600" height="186" fill="url(#water)"/>
    <g stroke="#f7fff1" stroke-width="6" stroke-linecap="round" fill="none">
      <path d="M48 444h79m95 87h98m-35 16h70m-4 -110h100m117 45h110m-54 -17h82m21 72h99m520 -110h80m-122 121h66"/>
      <ellipse cx="1170" cy="477" rx="292" ry="64" stroke-width="3"/>
      <ellipse cx="1170" cy="477" rx="330" ry="81" opacity=".6" stroke-width="3"/>
    </g>
    <use href="#pad" transform="translate(1170 464) scale(1.64)"/>
    <use href="#pad" transform="translate(496 529) scale(.7)"/>
    <use href="#bloom" transform="translate(493 525) scale(.9)"/>
    <use href="#pad" transform="translate(648 556) scale(.4)"/>
    <use href="#pad" transform="translate(1510 554) scale(.92)"/>
    <use href="#bloom" transform="translate(1502 547)"/>
    <use href="#reed" transform="translate(38 635) scale(.92)"/>
    <use href="#reed" transform="translate(118 639) scale(.58)"/>
    <use href="#reed" transform="translate(1609 620) scale(.93)"/>
    <g transform="translate(117 143)">
      <ellipse rx="37" ry="21" transform="rotate(-15)" fill="#679946"/>
      <path d="M0 0L37 -25L45 -8Z" fill="#e2f2e7"/>
      <text x="65" y="19" font-size="54" font-weight="800" letter-spacing="12">GUAJI</text>
    </g>
    <text x="73" y="326" font-size="134" font-weight="900" stroke="{INK}" stroke-width="4" stroke-linejoin="round">呱叽的小池塘</text>
    <use href="#glint" x="936" y="276"/><use href="#glint" x="1378" y="369"/>
    {pose(row,col,955,20,433)}
    ''')


def button(label, dark):
    fg, bg, edge = (MILK, INK, '#112f29') if dark else (INK, '#dcf3ac', '#87b669')
    return scene(528, 124, f'''<rect y="8" width="528" height="116" rx="58" fill="{edge}"/>
      <rect width="528" height="116" rx="58" fill="{bg}"/>
      <path d="M94 33V68M76 51L94 70L112 51M63 71V83H125V71" fill="none" stroke="{fg}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>
      <text x="178" y="75" fill="{fg}" font-size="46" font-weight="700">{label}</text>''')


def render(page, name, w, h, svg):
    page.set_viewport_size({'width': w, 'height': h})
    page.set_content('<style>body{margin:0}svg{display:block}</style>'+svg)
    page.wait_for_function('document.fonts.status === "loaded"')
    page.screenshot(path=OUT/name, omit_background=True)


def gaze(page):
    # A cursor guide moves clockwise over the original sixteen look poses.
    with TemporaryDirectory() as tmp:
        for i in range(16):
            a = i*pi/8
            x,y = 182+143*sin(a),163-135*cos(a)
            svg = scene(364, 326, f'''<rect width="364" height="326" rx="32" fill="#e7f6ed"/>
              <ellipse cx="182" cy="163" rx="143" ry="135" stroke="#94c9b7" stroke-width="2"
                stroke-dasharray="3 9" fill="none"/>
              <use href="#pad" transform="translate(182 242) scale(.75)"/>
              {pose(9+i//8,i%8,86,47,192)}
              <path transform="translate({x} {y})" d="M-8 -11L-7 16L0 9L7 19L13 15L6 5L17 3Z"
                stroke="white" stroke-width="2.5" stroke-linejoin="round"/>''')
            render(page,Path(tmp)/f'{i:02}.png',364,326,svg)
        run(['ffmpeg','-loglevel','error','-y','-framerate','6','-i',tmp+'/%02d.png',
             '-filter_complex','split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=bayer',
             '-loop','0',str(OUT/'gaze.gif')],check=True)


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which('chromium'))
    page = browser.new_page()
    # A complete cover even on readers which only display the first frame.
    with TemporaryDirectory() as tmp:
        beats = [(3,2,750), (3,1,210), (3,0,240), (0,0,2050),
                 (0,3,180), (0,0,1600), (3,0,230), (3,1,200)]
        covers = {}
        for row, col, _ in beats:
            if (row, col) not in covers:
                path = Path(tmp)/f'{row}-{col}.png'
                render(page,path,1600,596,banner(row,col))
                covers[row,col] = Image.open(path).convert('RGB')
        frames = [covers[r,c] for r,c,_ in beats]
        frames[0].save(OUT/'pond.png',save_all=True,append_images=frames[1:],
                       duration=[ms for _,_,ms in beats],loop=0)
    render(page,'play.png',528,124,button('下载互动版',True))
    render(page,'pet.png',528,124,button('下载桌宠包',False))
    gaze(page)
    page = browser.new_page(viewport={'width':1440,'height':900},device_scale_factor=2)
    page.set_content((ROOT/'guaji.html').read_text(encoding='utf-8'))
    page.wait_for_selector('#pet[data-pose]')
    page.wait_for_function('document.fonts.status === "loaded"')
    with TemporaryDirectory() as tmp:
        path = tmp+'/app.png'
        page.screenshot(path=path,animations='disabled')
        run(['ffmpeg','-loglevel','error','-y','-i',path,'-vf','scale=1600:-1:flags=lanczos',
             str(OUT/'app.png')],check=True)
    browser.close()
