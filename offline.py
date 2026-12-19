from pathlib import Path
from base64 import b64encode
d=Path(__file__).resolve().parent/'dist'
def data(name,mime):
 return 'data:'+mime+';base64,'+b64encode((d/name).read_bytes()).decode()
css=(d/'style.css').read_text(encoding='utf-8').replace('spritesheet.webp',data('spritesheet.webp','image/webp'))
html=(d/'index.html').read_text(encoding='utf-8').replace('<link rel="stylesheet" href="style.css">','<style>'+css+'</style>').replace('<script src="guaji.js"></script>','<script>'+(d/'guaji.js').read_text(encoding='utf-8')+'</script>').replace('href="guaji-pet.zip" download','href="'+data('guaji-pet.zip','application/zip')+'" download="guaji-pet.zip"')
notices='\n\n'.join((d.parent/name).read_text(encoding='utf-8') for name in ['LICENSE','ASSETS-LICENSE.md'])
html=html.replace('</html>', '<!--\n'+notices+'\n-->\n</html>')
(d.parent/'guaji.html').write_text(html, encoding='utf-8')
