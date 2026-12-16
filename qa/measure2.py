from playwright.sync_api import sync_playwright
JS = """() => { const t=document.querySelector('.phx-hours'); const col=t.closest('.phx-footcol');
  const f=document.querySelectorAll('.phx-foottop>div')[1]; const p=f.querySelector('p');
  const r=document.createRange(); r.selectNodeContents(p); const lines=[...r.getClientRects()].map(x=>Math.round(x.width));
  const btn=[...document.querySelectorAll('.phx-footcta .phx-btn')].map(b=>Math.round(b.scrollWidth));
  return {tableNeed:Math.round(t.scrollWidth), hoursCol:Math.round(col.getBoundingClientRect().width), findLines:lines, btn} }"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.route('**/*', lambda r: r.abort() if r.request.url.startswith('http') else r.continue_())
    pg.goto('file:///home/claude/phoenix/qa/qa-work.html'); pg.wait_for_timeout(500)
    for w in [1101,1280]:
        pg.set_viewport_size({'width': w, 'height': 900}); pg.wait_for_timeout(100)
        pg.add_style_tag(content='#phx .phx-hours{width:auto!important}')
        print(w, pg.evaluate(JS))
    b.close()
