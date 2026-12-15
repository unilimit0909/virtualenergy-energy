"""Hero figure: xEMS applied to diverse demand-side sites (KO/EN). Re-run to regenerate the figure in versions/v4-device-to-grid (index.html and en/index.html)."""

SYMBOLS = '''
    <symbol id="i-apt" viewBox="0 0 32 32"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M5 28V10h9v18M14 28V5h13v23M3 28h26"/><path d="M8 14h3M8 18h3M8 22h3M17 9h3M22 9h2M17 13h3M22 13h2M17 17h3M22 17h2M17 21h3M22 21h2"/></g></symbol>
    <symbol id="i-tower" viewBox="0 0 32 32"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M10 28V7l6-3 6 3v21M3 28h26M16 4V1"/><path d="M13 10h6M13 14h6M13 18h6M13 22h6"/></g></symbol>
    <symbol id="i-mart" viewBox="0 0 32 32"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M5 14h22v14H5zM3 14l3-7h20l3 7M2 28h28"/><path d="M13 28v-8h6v8M7 18h4M21 18h4"/></g></symbol>
    <symbol id="i-factory" viewBox="0 0 32 32"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M3 28V16l7-4v4l7-4v4l7-4v16zM24 12V4h3v10M2 28h28"/><path d="M7 22h3M13 22h3M19 22h3"/></g></symbol>
    <symbol id="i-warehouse" viewBox="0 0 32 32"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M3 28V12l13-7 13 7v16M2 28h28"/><path d="M9 28V17h14v11M9 20.5h14M9 24h14"/></g></symbol>
    <symbol id="i-parking" viewBox="0 0 32 32"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><rect x="5" y="4" width="22" height="24" rx="4"/><path d="M13 23V9h4.5a4 4 0 0 1 0 8H13"/></g></symbol>
    <symbol id="i-port" viewBox="0 0 32 32"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M6 28V5h14M6 9l5-4M18 5v6"/><path d="M15 11h6v3h-6zM12 19h16v9H12zM17.3 19v9M22.6 19v9M2 28h28"/></g></symbol>
    <symbol id="i-ship" viewBox="0 0 32 32"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M3 18h26l-4 7H7zM8 18v-6h13v6M12 12V8h5v4"/><path d="M15.5 13.5 14 16h2.6l-1.4 2.5" stroke-linecap="round"/><path d="M3 29c2 0 2-1 4-1s2 1 4 1 2-1 4-1 2 1 4 1 2-1 4-1 2 1 4 1"/></g></symbol>'''

L = {
 'ko': dict(
  aria_fig='다양한 수요처에 맞춤 xEMS를 적용하고 VPP와 전력시장으로 잇는 적용 지도',
  title='xEMS 적용 지도', sub='다양한 수요처에서 전력시장까지',
  lg_power='에너지·유연성', lg_ctrl='제어·데이터', lg_prot='보호·보안',
  svg_aria='아파트, 고층건물, 대형마트, 제조시설, 물류창고, 주차장, EV 충전소, 스마트항만, 전기선박 같은 다양한 수요처에 맞춤 xEMS를 적용합니다. xEMS 모듈은 MRC-EMS 공통 엔진 위에서 돌고 ADS & CPS 보안으로 보호되며, VPP 사업자를 거치거나 직접 전력시장에 참여합니다.',
  sites='다양한 수요처', sites_sub='에너지 소비 고객', service='진단·설계 엔지니어링 + 운영 서비스', fit='맞춤 적용',
  panel='xEMS 솔루션', sec='ADS & CPS 보안', engine='MRC-EMS 공통 엔진', engine_sub='자원 · 상황 · 관계 · 제어',
  steps='진단 · 예측 · 설계 → 운영',
  vpp='VPP 사업자', vpp_sub1='솔루션 · 컨설팅 제공', vpp_sub2='진단 · 예측 · 설계',
  mkt='전력시장 · VPP 시장', mkt_sub='도매 · DR · 보조서비스', direct='직접 참여', direct_note='자원을 가진 고객은 직접 참여',
  hint='수요처를 누르면 맞춤 모듈이 표시됩니다', shield_x=672,
  names=['아파트','고층건물','대형마트','제조시설','물류창고','주차장','EV 충전소','스마트항만','전기선박'],
 ),
 'en': dict(
  aria_fig='Map of xEMS applied to diverse demand-side sites and linked to VPPs and the power market',
  title='xEMS map', sub='From diverse sites to the power market',
  lg_power='Energy · flexibility', lg_ctrl='Control · data', lg_prot='Protection · security',
  svg_aria='A tailored xEMS is applied to diverse sites such as apartments, high-rises, hypermarkets, factories, warehouses, car parks, EV charging stations, smart ports and electric ships. The xEMS modules run on the common MRC-EMS engine, are protected by ADS & CPS Security, and reach the power market through VPP operators or directly.',
  sites='Diverse sites', sites_sub='Energy consumers', service='Diagnosis & design engineering + operation', fit='Tailored',
  panel='xEMS solutions', sec='ADS & CPS Security', engine='MRC-EMS common engine', engine_sub='Resource · context · relation · control',
  steps='Diagnose · forecast · design → operate',
  vpp='VPP operators', vpp_sub1='Solutions and consulting', vpp_sub2='Diagnose · forecast · design',
  mkt='Power market · VPP', mkt_sub='Wholesale · DR · ancillary', direct='Direct', direct_note='Asset owners can take part directly',
  hint='Tap a site to see its modules', shield_x=644,
  names=['Apartments','High-rise','Hypermarket','Factory','Warehouse','Car park','EV station','Smart port','Electric ship'],
 ),
}

ICONS = ['i-apt', 'i-tower', 'i-mart', 'i-factory', 'i-warehouse', 'i-parking', 'i-charger', 'i-port', 'i-ship']
MODS = {  # modules applied to each site
 0: ['CEMS', 'HEMS', 'EVCS'], 1: ['BEMS', 'HVAC'], 2: ['BEMS', 'HVAC'], 3: ['FEMS', 'MG'],
 4: ['FEMS', 'EVCS'], 5: ['EVCS'], 6: ['EVCS', 'EV'], 7: ['MG', 'FEMS'], 8: ['EV', 'MG'],
}
MODULES = [('HEMS', 'HEMS'), ('EV', 'EV-EMS'), ('HVAC', 'HVAC EMS'),
           ('BEMS', 'BEMS'), ('EVCS', 'EVCS-EMS'), ('FEMS', 'FEMS'),
           ('CEMS', 'CEMS'), ('MG', 'MG EMS'), ('CLOUD', 'Cloud EMS')]
INK, INK3, POWER, CTRL, PROT, SHEET = '#1E2226', '#7B848A', '#8A4B2A', '#1F56C4', '#B9C21B', '#F7F8F6'


def esc(s):
    return s.replace('&', '&amp;')


def arrow_defs():
    return ('<defs><marker id="xa-c" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            '<path d="M1 1l8 4-8 4" fill="none" stroke="%s" stroke-width="1.6"/></marker>'
            '<marker id="xa-p" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            '<path d="M1 1l8 4-8 4" fill="none" stroke="%s" stroke-width="1.8"/></marker></defs>') % (CTRL, POWER)


def tile(i, x, y, w, h, t, icon=30, fs=12.5):
    name = t['names'][i]
    m = ' '.join(MODS[i])
    cx = x + w / 2
    return ('<g class="xs" data-m="%s" tabindex="0" role="button" aria-label="%s">'
            '<rect x="%d" y="%d" width="%d" height="%d" rx="8" fill="#fff" stroke="#C9CFCB"/>'
            '<use href="#%s" x="%.1f" y="%d" width="%d" height="%d" style="color:%s"/>'
            '<text x="%.1f" y="%d" text-anchor="middle" font-size="%s" font-weight="600" fill="%s">%s</text></g>') % (
        m, esc(name), x, y, w, h, ICONS[i], cx - icon / 2, y + 10, icon, icon, INK, cx, y + h - 11, fs, INK, esc(name))


def module(key, label, x, y, w, h, fs=13):
    dark = key == 'CLOUD'
    return ('<g class="xm" data-k="%s"><rect x="%d" y="%d" width="%d" height="%d" rx="6" fill="%s" stroke="%s" stroke-width="1.2"/>'
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="%s" font-weight="650" fill="%s">%s</text></g>') % (
        key, x, y, w, h, INK if dark else '#fff', INK, x + w / 2, y + h / 2 + fs * .36, fs, '#fff' if dark else INK, label)


def desktop(t):
    o = ['<svg class="h" viewBox="0 0 1120 420" role="img" aria-label="%s">' % esc(t['svg_aria']), arrow_defs()]
    # left: sites
    o.append('<text x="30" y="30" font-size="14" font-weight="700" fill="%s">%s</text>' % (INK, esc(t['sites'])))
    o.append('<text x="30" y="48" font-size="12" fill="%s">%s</text>' % (INK3, esc(t['sites_sub'])))
    xs, ys, w, h = [30, 160, 290], [64, 162, 260], 118, 86
    for i in range(9):
        o.append(tile(i, xs[i % 3], ys[i // 3], w, h, t))
    o.append('<text x="30" y="378" font-size="12" fill="%s">%s</text>' % (INK3, esc(t['service'])))
    o.append('<text x="30" y="398" font-size="11.5" fill="%s">%s</text>' % (INK3, esc(t['hint'])))
    # site bus -> panel
    o.append('<g stroke="%s" stroke-width="1.6" fill="none" stroke-dasharray="5 4">' % CTRL)
    for y in (107, 205, 303):
        o.append('<path d="M408 %dH440"/>' % y)
    o.append('<path d="M440 107V303"/><path d="M440 205H478" marker-end="url(#xa-c)"/></g>')
    o.append('<text x="458" y="255" transform="rotate(-90 458 255)" text-anchor="middle" font-size="11.5" font-weight="600" fill="%s">%s</text>' % (CTRL, esc(t['fit'])))
    # panel
    o.append('<rect x="484" y="40" width="316" height="330" rx="12" fill="%s" stroke="%s" stroke-width="2.5"/>' % ('#EEF1EE', PROT))
    o.append('<text x="504" y="70" font-size="15" font-weight="700" fill="%s">%s</text>' % (INK, esc(t['panel'])))
    o.append('<use href="#i-shield" x="%d" y="55" width="20" height="20" style="color:%s"/>' % (t['shield_x'], INK))
    o.append('<text x="782" y="70" text-anchor="end" font-size="12" font-weight="600" fill="%s">%s</text>' % (INK, esc(t['sec'])))
    mx, my, mw, mh = [504, 600, 696], [88, 134, 180], 86, 36
    for j, (k, lab) in enumerate(MODULES):
        o.append(module(k, lab, mx[j % 3], my[j // 3], mw, mh))
    o.append('<rect x="504" y="236" width="278" height="56" rx="8" fill="%s"/>' % INK)
    o.append('<use href="#i-core" x="516" y="248" width="32" height="32" style="color:#fff"/>')
    o.append('<text x="558" y="261" font-size="14.5" font-weight="700" fill="#fff">%s</text>' % esc(t['engine']))
    o.append('<text x="558" y="280" font-size="11.5" fill="#B9C0C3">%s</text>' % esc(t['engine_sub']))
    o.append('<path d="M547 216V236M643 216V236M739 216V236" stroke="%s" stroke-width="1.4" stroke-dasharray="3 3"/>' % CTRL)
    o.append('<text x="504" y="320" font-size="12" fill="%s">%s</text>' % (INK3, esc(t['steps'])))
    # right: VPP operator + market
    o.append('<path d="M800 106H860" stroke="%s" stroke-width="1.6" stroke-dasharray="5 4" fill="none" marker-end="url(#xa-c)"/>' % CTRL)
    o.append('<rect x="864" y="70" width="226" height="74" rx="8" fill="#fff" stroke="%s" stroke-width="1.4"/>' % INK)
    o.append('<text x="882" y="98" font-size="14.5" font-weight="700" fill="%s">%s</text>' % (INK, esc(t['vpp'])))
    o.append('<text x="882" y="117" font-size="12" fill="%s">%s</text>' % ('#4A5157', esc(t['vpp_sub1'])))
    o.append('<text x="882" y="133" font-size="11.5" fill="%s">%s</text>' % (INK3, esc(t['vpp_sub2'])))
    o.append('<path d="M977 144V206" stroke="%s" stroke-width="2.4" fill="none" marker-end="url(#xa-p)"/>' % POWER)
    o.append('<rect x="864" y="212" width="226" height="96" rx="10" fill="#fff" stroke="%s" stroke-width="1.4" stroke-dasharray="6 4"/>' % INK)
    o.append('<use href="#i-grid" x="880" y="228" width="40" height="40" style="color:%s"/>' % INK)
    o.append('<text x="928" y="248" font-size="14" font-weight="700" fill="%s">%s</text>' % (INK, esc(t['mkt'])))
    o.append('<text x="928" y="267" font-size="11.5" fill="%s">%s</text>' % (INK3, esc(t['mkt_sub'])))
    o.append('<path d="M800 262H860" stroke="%s" stroke-width="2.4" fill="none" marker-end="url(#xa-p)"/>' % POWER)
    o.append('<path d="M800 262H860" stroke="#F3D9C9" stroke-width="1.4" class="flow"/>')
    o.append('<text x="830" y="254" text-anchor="middle" font-size="11" font-weight="600" fill="%s">%s</text>' % (POWER, esc(t['direct'])))
    o.append('<text x="977" y="330" text-anchor="middle" font-size="11.5" fill="%s">%s</text>' % (INK3, esc(t['direct_note'])))
    o.append('</svg>')
    return '\n        '.join(o)


def mobile(t):
    o = ['<svg class="v" viewBox="0 0 340 760" role="img" aria-label="%s">' % esc(t['svg_aria']), arrow_defs()]
    o.append('<text x="10" y="20" font-size="14" font-weight="700" fill="%s">%s</text>' % (INK, esc(t['sites'])))
    o.append('<text x="10" y="37" font-size="11.5" fill="%s">%s</text>' % (INK3, esc(t['service'])))
    xs, ys, w, h = [10, 118, 226], [48, 132, 216], 104, 76
    for i in range(9):
        o.append(tile(i, xs[i % 3], ys[i // 3], w, h, t, icon=26, fs=11.5))
    o.append('<path d="M170 296V330" stroke="%s" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#xa-c)"/>' % CTRL)
    o.append('<text x="180" y="318" font-size="11" font-weight="600" fill="%s">%s</text>' % (CTRL, esc(t['fit'])))
    o.append('<rect x="10" y="336" width="320" height="262" rx="12" fill="#EEF1EE" stroke="%s" stroke-width="2.5"/>' % PROT)
    o.append('<text x="26" y="362" font-size="14" font-weight="700" fill="%s">%s</text>' % (INK, esc(t['panel'])))
    o.append('<text x="314" y="362" text-anchor="end" font-size="11" font-weight="600" fill="%s">%s</text>' % (INK, esc(t['sec'])))
    mx, my, mw, mh = [26, 126, 226], [376, 416, 456], 90, 32
    for j, (k, lab) in enumerate(MODULES):
        o.append(module(k, lab, mx[j % 3], my[j // 3], mw, mh, fs=12))
    o.append('<rect x="26" y="502" width="290" height="50" rx="8" fill="%s"/>' % INK)
    o.append('<use href="#i-core" x="36" y="511" width="30" height="30" style="color:#fff"/>')
    o.append('<text x="74" y="523" font-size="13.5" font-weight="700" fill="#fff">%s</text>' % esc(t['engine']))
    o.append('<text x="74" y="541" font-size="10.5" fill="#B9C0C3">%s</text>' % esc(t['engine_sub']))
    o.append('<text x="26" y="578" font-size="11.5" fill="%s">%s</text>' % (INK3, esc(t['steps'])))
    o.append('<path d="M90 598V636" stroke="%s" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#xa-c)"/>' % CTRL)
    o.append('<path d="M250 598V636" stroke="%s" stroke-width="2.4" marker-end="url(#xa-p)"/>' % POWER)
    o.append('<text x="258" y="622" font-size="11" font-weight="600" fill="%s">%s</text>' % (POWER, esc(t['direct'])))
    o.append('<rect x="10" y="642" width="156" height="72" rx="8" fill="#fff" stroke="%s" stroke-width="1.4"/>' % INK)
    o.append('<text x="22" y="668" font-size="13.5" font-weight="700" fill="%s">%s</text>' % (INK, esc(t['vpp'])))
    o.append('<text x="22" y="686" font-size="10.5" fill="#4A5157">%s</text>' % esc(t['vpp_sub1']))
    o.append('<text x="22" y="702" font-size="10" fill="%s">%s</text>' % (INK3, esc(t['vpp_sub2'])))
    o.append('<path d="M166 678H178" stroke="%s" stroke-width="2.4" marker-end="url(#xa-p)"/>' % POWER)
    o.append('<rect x="182" y="642" width="148" height="72" rx="8" fill="#fff" stroke="%s" stroke-width="1.4" stroke-dasharray="6 4"/>' % INK)
    o.append('<use href="#i-grid" x="192" y="652" width="26" height="26" style="color:%s"/>' % INK)
    mk = t['mkt'].split(' · ', 1)
    o.append('<text x="224" y="668" font-size="13" font-weight="700" fill="%s">%s</text>' % (INK, esc(mk[0])))
    o.append('<text x="224" y="684" font-size="11" font-weight="600" fill="%s">%s</text>' % (INK, esc(mk[1] if len(mk) > 1 else '')))
    o.append('<text x="194" y="704" font-size="10" fill="%s">%s</text>' % (INK3, esc(t['mkt_sub'])))
    o.append('<text x="10" y="740" font-size="11" fill="%s">%s</text>' % (INK3, esc(t['hint'])))
    o.append('</svg>')
    return '\n        '.join(o)


def figure(lang):
    t = L[lang]
    head = ('<figure class="sld xmap" aria-label="%s">\n      <figcaption class="sld-head">\n'
            '        <span><b>%s</b> %s</span>\n'
            '        <span class="legend"><span><i style="border-color:var(--power)"></i>%s</span>'
            '<span><i style="border-color:var(--control);border-top-style:dashed"></i>%s</span>'
            '<span><i style="border-color:var(--protect)"></i>%s</span></span>\n      </figcaption>\n\n      ') % (
        esc(t['aria_fig']), esc(t['title']), esc(t['sub']), esc(t['lg_power']), esc(t['lg_ctrl']), esc(t['lg_prot']))
    return head + desktop(t) + '\n\n      ' + mobile(t) + '\n    </figure>'


CSS = '''
.xmap .xs{cursor:pointer;outline:none}
.xmap .xs rect{transition:fill .15s,stroke .15s}
.xmap .xs:hover rect,.xmap .xs:focus-visible rect,.xmap .xs.on rect{fill:#FBF3EE;stroke:var(--power);stroke-width:1.6}
.xmap .xm rect{transition:fill .15s,stroke .15s}
.xmap .xm.on rect{fill:var(--power);stroke:var(--power)}
.xmap .xm.on text{fill:#fff}
.xmap .xm[data-k="CLOUD"].on rect{fill:var(--power)}
@media (max-width:720px){.xmap .sld-head{flex-direction:column;gap:8px}}
'''

JS = '''
  (function(){
    document.querySelectorAll('.xmap').forEach(function(fig){
      function set(el){
        fig.querySelectorAll('.xs').forEach(function(s){s.classList.toggle('on',s===el)});
        var m=el?el.getAttribute('data-m').split(' '):[];
        fig.querySelectorAll('.xm').forEach(function(x){x.classList.toggle('on',m.indexOf(x.getAttribute('data-k'))>-1)});
      }
      fig.querySelectorAll('.xs').forEach(function(s){
        s.addEventListener('mouseenter',function(){set(s)});
        s.addEventListener('focus',function(){set(s)});
        s.addEventListener('click',function(){set(s)});
        s.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();set(s)}});
      });
      fig.addEventListener('mouseleave',function(){set(null)});
    });
  })();
'''
