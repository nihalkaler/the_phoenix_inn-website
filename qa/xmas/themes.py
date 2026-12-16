# Christmas menu theme options, scoped to the three Christmas menu panels and their cards
P = '#phx #phx-menu-festive,#phx #phx-menu-xmasday,#phx #phx-menu-boxing'
def scope(sel):
    return ','.join(f'#phx #phx-menu-{m} {sel}' for m in ['festive','xmasday','boxing'])
STARS = ('radial-gradient(circle at 15% 25%,rgba(220,195,150,.55) 0 1.1px,transparent 1.9px),'
         'radial-gradient(circle at 62% 70%,rgba(255,255,255,.32) 0 .9px,transparent 1.6px),'
         'radial-gradient(circle at 82% 18%,rgba(220,195,150,.4) 0 .8px,transparent 1.5px)')
SZ = '131px 97px,173px 139px,89px 113px'
def light(name, bg, bg2, accent):
    # coloured title band with a sprinkle of stars, cream menu below with themed headings
    return f'''
{P}{{--xb:{bg};--xb2:{bg2};--xa:{accent}}}
{scope('.phx-panelhead')}{{background:{STARS},linear-gradient(160deg,var(--xb),var(--xb2));background-size:{SZ},auto;color:#f4ebd3;border-bottom:0}}
{scope('.phx-panelhead h3')}{{color:#dcc396}}
{scope('.phx-panelhead .phx-eyebrow')}{{color:#dcc396}}
{scope('.phx-panelhead p:not(.phx-eyebrow)')}{{color:rgba(244,235,211,.82)}}
{scope('.phx-panelhead p b')}{{color:#fff}}
{scope('.phx-btn--ink')}{{border-color:rgba(244,235,211,.7);color:#f4ebd3}}
{scope('.phx-btn--ink:hover')}{{background:#f4ebd3;color:var(--xb)}}
{scope('.phx-btn--ember')}{{background:#dcc396;color:var(--xb)}}
{scope('.phx-btn--ember:hover')}{{background:#f4ebd3}}
{scope('.phx-close')}{{border-color:rgba(244,235,211,.45);color:#f4ebd3}}
{scope('.phx-filter-k')}{{color:var(--xa)}}
{scope('.phx-chip[aria-pressed="true"]')}{{background:var(--xb);border-color:var(--xb)}}
{scope('.phx-sec h4')}{{color:var(--xa)}}
{scope('.phx-sec h4::after')}{{background:#c9a65d;opacity:.8}}
{scope('.phx-pbody')}{{scrollbar-color:#c9a65d #efe7d6}}
{scope('.phx-fold[aria-expanded="true"] .phx-fold-i')}{{background:var(--xb);border-color:var(--xb)}}
'''
A = light('evergreen', '#1f3d31', '#142a22', '#1f3d31')
B = light('claret', '#5e1b26', '#3f1119', '#7a2230')
C = f'''
{P}{{--xb:#1b2130;--xb2:#121722;background:linear-gradient(180deg,#1b2130,#141926);color:#f4ebd3}}
{scope('.phx-panelhead')}{{background:{STARS};background-size:{SZ};border-bottom:1px solid rgba(220,195,150,.25)}}
{scope('.phx-panelhead h3')}{{color:#dcc396}}
{scope('.phx-panelhead .phx-eyebrow')}{{color:#dcc396}}
{scope('.phx-panelhead p:not(.phx-eyebrow)')}{{color:rgba(244,235,211,.78)}}
{scope('.phx-panelhead p b')}{{color:#fff}}
{scope('.phx-btn--ink')}{{border-color:rgba(244,235,211,.7);color:#f4ebd3}}
{scope('.phx-btn--ember')}{{background:#dcc396;color:#1b2130}}
{scope('.phx-close')}{{border-color:rgba(244,235,211,.45);color:#f4ebd3}}
{scope('.phx-filter')}{{background:rgba(255,255,255,.04);border-bottom-color:rgba(220,195,150,.2)}}
{scope('.phx-filter-k')}{{color:#dcc396}}
{scope('.phx-chip')}{{background:transparent;border-color:rgba(244,235,211,.35);color:#f4ebd3}}
{scope('.phx-chip[aria-pressed="true"]')}{{background:#dcc396;border-color:#dcc396;color:#1b2130}}
{scope('.phx-sec h4')}{{color:#dcc396}}
{scope('.phx-sec h4::after')}{{background:#dcc396;opacity:.45}}
{scope('.phx-n')}{{color:#f4ebd3}}
{scope('.phx-t')}{{color:rgba(244,235,211,.6)}}
{scope('.phx-d')}{{color:rgba(244,235,211,.66)}}
{scope('.phx-x')}{{color:#e9a27f}}
{scope('.phx-p')}{{color:#f4ebd3}}
{scope('.phx-row::after')}{{border-bottom-color:rgba(220,195,150,.4)}}
{scope('.phx-secnote')}{{color:rgba(244,235,211,.66)}}
{scope('.phx-more')}{{background:linear-gradient(to bottom,rgba(20,25,38,0),#141926 72%);color:#dcc396}}
{scope('.phx-pbody')}{{scrollbar-color:#6c6a5e #1b2130}}
{scope('.phx-fold-i')}{{border-color:rgba(244,235,211,.35)}}
{scope('.phx-fold[aria-expanded="true"] .phx-fold-i')}{{background:#dcc396;border-color:#dcc396;color:#1b2130}}
{scope('.phx-sec')}{{border-bottom-color:rgba(220,195,150,.18)}}
'''
CARDS = {'A':'#phx .phx-card .phx-plate--xmas{background:'+STARS+',linear-gradient(160deg,#1f3d31,#142a22);background-size:'+SZ+',auto;color:#dcc396}',
         'B':'#phx .phx-card .phx-plate--xmas{background:'+STARS+',linear-gradient(160deg,#5e1b26,#3f1119);background-size:'+SZ+',auto;color:#dcc396}',
         'C':'#phx .phx-card .phx-plate--xmas{background:'+STARS+',linear-gradient(160deg,#1b2130,#121722);background-size:'+SZ+',auto;color:#dcc396}'}
