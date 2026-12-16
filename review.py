from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844});p.set_default_timeout(2500)
 p.on('pageerror',lambda e:print('ERROR',e))
 p.add_init_script("const D=Date;window.Date=class extends D{static now(){return D.now()+Number(sessionStorage.shift||0)}constructor(...a){super(...(a.length?a:[Date.now()]))}}")
 p.goto('file://'+os.path.abspath('PIXEL-PETT-v1.8.html'))
 t=p.locator('#trip')
 print(p.locator('body').inner_text()[:380],t.bounding_box())
 for i in range(3):
  if i:
   t.locator('summary').click()
   t.locator('.directions button').first.click()
  t.locator('.paths button').first.click()
  t.locator('.paths button').first.click()
  t.locator('.returnEarly').click()
  p.get_by_text('拆开旅行包',exact=True).click()
  print(t.inner_text()[:130])
 for i in range(10):
  if i:p.get_by_text('再画一笔',exact=True).click()
  p.locator('#ink canvas').click()
  p.get_by_text('点一盏星灯',exact=True).click()
 print(p.evaluate('JSON.parse(localStorage.pixel_pet_ink_16).pages.map(x=>x.kind)'))
 p.evaluate('sessionStorage.shift=30*86400000')
 p.reload()
 print(t.inner_text()[:175],p.locator('#ink').inner_text()[:190])
 print(p.evaluate('JSON.parse(localStorage.pixel_pet_ink_16).pages.map(x=>x.phase)'))
