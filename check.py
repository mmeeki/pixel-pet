from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox'])
 for gift in ['点一盏星灯','种一枝花']:
  p=b.new_page(viewport={'width':390,'height':844});p.set_default_timeout(4500)
  p.on('pageerror',lambda e:print('ERROR',e))
  p.goto('file://'+os.path.abspath('PIXEL-PETT-v1.8.html'))
  p.locator('#ink canvas').click()
  p.get_by_text(gift,exact=True).click()
  with p.expect_download() as d:p.get_by_text('寄互动明信片').click()
  d.value.save_as('Bluebird.html')
  q=b.new_page();q.on('pageerror',lambda e:print('ERROR',e));q.goto('file://'+os.path.abspath('Bluebird.html'));q.locator('canvas').click();q.wait_for_timeout(250)
  with q.expect_download(timeout=2500) as r:q.locator('#reply').click()
  print(r.value.suggested_filename);q.close()
  print(p.locator('.bird').inner_text(),p.evaluate('document.documentElement.scrollWidth'))
  for i in range(3):
   p.evaluate("""age=>{let k='pixel_pet_ink_16',d=JSON.parse(localStorage[k]);d.pages[0].at=Date.now()-age;localStorage[k]=JSON.stringify(d)}""",[65000,86410000,604810000][i] if gift.startswith('点') else 604810000)
   p.reload()
   p.locator('.bird button').first.click()
   p.get_by_text('再听',exact=True).wait_for()
   for n in p.locator('.bird div').inner_text().split()[1:]:p.locator('.bird').get_by_text(n,exact=True).click()
   print(p.locator('.bird').inner_text())
  p.reload();assert '3 / 3' in p.locator('.bird').inner_text()
  p.close()
