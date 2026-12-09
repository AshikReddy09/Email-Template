import sys
BASE = sys.argv[1] if len(sys.argv)>1 else 'assets/'
OUT  = sys.argv[2] if len(sys.argv)>2 else 'index.html'
if not BASE.endswith('/'): BASE+='/'
EMAIL='hello@varnio.co.in'; SITE='https://varnio.co.in/'; LI='https://www.linkedin.com/company/varnio-tech/'
BOOK='https://calendar.app.google/U5Lz2ktiA81wtvpT9'
MAIL=f'mailto:{EMAIL}?subject=Business%20Enquiry%20%E2%80%93%20VARNIO'
LIME='#D6FB26'; BLK='#111311'; GRA='#171A17'; WARM='#F4F5F0'; SEC='#9AA39A'; LN='#2A2F2A'
HF="'Bricolage Grotesque',Manrope,'Segoe UI',Helvetica,Arial,sans-serif"
BF="'Instrument Sans',Aptos,Manrope,'Segoe UI',Helvetica,Arial,sans-serif"
MF="'DM Mono',Consolas,'Courier New',monospace"
A=lambda n: BASE+n

def label(t,color=LIME):
    return f'<p style="margin:0 0 14px 0;font-family:{MF};font-size:11px;line-height:16px;letter-spacing:2px;text-transform:uppercase;color:{color};">&#9679;&nbsp; {t}</p>'

partners=[
 ('01','Google Cloud','Cloud &amp; Infrastructure','Scalable foundations for modern applications, analytics and AI workloads.'),
 ('02','Atlassian','Enterprise Collaboration &amp; Workflow Management','Structured workflows that keep teams, delivery and decisions aligned.'),
 ('03','OpenAI','Artificial Intelligence &amp; Intelligent Automation','Applied AI that turns repetitive effort into intelligent automation.'),
 ('04','Snowflake','Data Cloud &amp; Data Intelligence','A unified data foundation for trusted analytics and confident decisions.'),
 ('05','monday.com','Work Management &amp; Business Operations','Flexible work management that brings clarity to everyday operations.'),
]
cards=''
for n,name,dom,cap in partners:
    cards+=f'''<tr><td style="padding:0 0 10px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
<td width="4" bgcolor="{LIME}" style="width:4px;background:{LIME};font-size:0;line-height:0;">&nbsp;</td>
<td bgcolor="{GRA}" style="background:{GRA};border:1px solid {LN};border-left:0;padding:20px 22px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
<td style="font-family:{MF};font-size:11px;letter-spacing:2px;color:{LIME};padding-bottom:6px;">{n} &nbsp;/&nbsp; <span style="color:{SEC};">{dom.upper()}</span></td></tr>
<tr><td style="font-family:{HF};font-size:24px;line-height:30px;font-weight:800;color:{WARM};padding-bottom:6px;">{name}</td></tr>
<tr><td style="font-family:{BF};font-size:15px;line-height:23px;color:#C4CBD0;">{cap}</td></tr></table></td></tr></table></td></tr>'''

caps=[('strategy','Strategic Technology Consulting','Roadmaps, architecture and priorities grounded in what the business actually needs.'),
 ('ai','AI &amp; Intelligent Automation','From use-case discovery to automation that fits the way your teams really work.'),
 ('cloud','Cloud &amp; Digital Infrastructure','Secure, scalable foundations that modernise how you build and run.'),
 ('workflow','Enterprise Workflow Solutions','Connected processes and tooling that remove friction across teams.'),
 ('data','Data Engineering &amp; Intelligence','Reliable data pipelines and insight your leaders can act on.'),
 ('software','Custom Software &amp; Digital Platforms','Purpose-built products and platforms, designed and delivered end to end.')]
capcells=''
for k,(ic,t,d) in enumerate(caps):
    capcells+=f'''<div style="display:inline-block;width:100%;max-width:272px;vertical-align:top;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="padding:0 12px 28px 0;">
<img src="{A('icon-'+ic+'.png')}" width="140" height="100" alt="" style="display:block;border:0;width:140px;height:100px;margin-bottom:14px;">
<p style="margin:0 0 6px 0;font-family:{MF};font-size:11px;letter-spacing:2px;color:#4A5547;">0{k+1} / 06</p>
<p style="margin:0 0 6px 0;font-family:{HF};font-size:18px;line-height:23px;font-weight:800;color:{BLK};">{t}</p>
<p style="margin:0;font-family:{BF};font-size:14px;line-height:22px;color:#3B4650;">{d}</p></td></tr></table></div>'''

def btn(text,href,bg,fg,border,pad='17px 30px'):
    return f'<a href="{href}" target="_blank" style="display:inline-block;background:{bg};border:2px solid {border};color:{fg};font-family:{HF};font-size:14px;line-height:18px;font-weight:800;letter-spacing:1.5px;text-decoration:none;padding:{pad};border-radius:999px;">{text}</a>'

html=f'''<!DOCTYPE html>
<html lang="en" xmlns="http://www.w3.org/1999/xhtml">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="supported-color-schemes" content="light dark">
<title>Five Ecosystems. One Vision. Introducing VARNIO's Expanding Technology Network.</title>
</head>
<body style="margin:0;padding:0;background:{BLK};-webkit-text-size-adjust:100%;">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;color:{BLK};font-size:1px;line-height:1px;">Discover the technology ecosystem strengthening VARNIO's approach to business transformation.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{BLK}" style="background:{BLK};"><tr><td align="center">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;">

<!-- A. HERO -->
<tr><td bgcolor="{BLK}" style="background:{BLK};line-height:0;font-size:0;">
<a href="{SITE}" target="_blank" style="text-decoration:none;">
<!--[if mso]><img src="{A('hero-static.png')}" width="600" alt="VARNIO. Five Ecosystems. One Vision. A Bigger Future. Google Cloud, Atlassian, OpenAI, Snowflake and monday.com, connected to VARNIO. Complexity, clarified." style="display:block;border:0;"><![endif]-->
<!--[if !mso]><!--><img src="{A('hero-animation.gif')}" width="600" alt="VARNIO. Five Ecosystems. One Vision. A Bigger Future. Google Cloud, Atlassian, OpenAI, Snowflake and monday.com, connected to VARNIO. Complexity, clarified." style="display:block;border:0;width:100%;max-width:600px;height:auto;"><!--<![endif]-->
</a></td></tr>
<tr><td bgcolor="{BLK}" align="center" style="background:{BLK};padding:8px 36px 6px 36px;">
<p style="margin:0 0 14px 0;font-family:{MF};font-size:12px;letter-spacing:2px;color:{LIME};">HI {{{{First_Name}}}},</p>
<p style="margin:0;font-family:{HF};font-size:20px;line-height:30px;font-weight:600;color:{WARM};">VARNIO is expanding its technology partnership ecosystem to help businesses turn <span style="color:{LIME};">complexity into opportunity.</span></p>
<img src="{A('scroll-cue.gif')}" width="60" height="48" alt="" style="display:block;border:0;margin:14px auto 0 auto;">
</td></tr>

<!-- B. ECOSYSTEM -->
<tr><td bgcolor="{BLK}" style="background:{BLK};padding:30px 28px 18px 28px;">
{label('01 / 04 &mdash; The ecosystem')}
<h2 style="margin:0 0 12px 0;font-family:{HF};font-size:30px;line-height:36px;font-weight:800;color:{WARM};letter-spacing:-0.5px;">Expanding the technology ecosystem behind tomorrow&rsquo;s business transformation.</h2>
<p style="margin:0 0 22px 0;font-family:{BF};font-size:16px;line-height:25px;color:#C4CBD0;">Five globally recognised platforms. Each one a distinct part of how VARNIO helps organisations navigate technology, innovation, automation and data.</p>
<img src="{A('signal-line.gif')}" width="544" alt="" style="display:block;border:0;width:100%;max-width:544px;height:auto;margin:0 0 18px 0;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{cards}</table>
</td></tr>

<!-- C. WHY IT MATTERS -->
<tr><td bgcolor="{WARM}" style="background:{WARM};padding:44px 28px 18px 28px;">
{label('Why this matters','#3B4650').replace(LIME,BLK) if False else label('02 / 04 &mdash; Why this matters','#3B4650')}
<h2 style="margin:0 0 14px 0;font-family:{HF};font-size:30px;line-height:36px;font-weight:800;color:{BLK};letter-spacing:-0.5px;">Technology is powerful. Applied with purpose, it becomes <span style="background:{LIME};padding:0 4px;">transformative.</span></h2>
<p style="margin:0 0 28px 0;font-family:{BF};font-size:16px;line-height:25px;color:#3B4650;">Access to technology is only the starting point. VARNIO pairs these capabilities with strategic thinking and hands-on execution, so that whatever {{{{Company_Name}}}} is working towards, the outcome is business value rather than another tool.</p>
<div style="font-size:0;">{capcells}</div>
</td></tr>

<!-- D. VISION -->
<tr><td bgcolor="{BLK}" style="background:{BLK};padding:48px 28px;">
{label('03 / 04 &mdash; The VARNIO vision')}
<h2 style="margin:0 0 20px 0;font-family:{HF};font-size:32px;line-height:38px;font-weight:800;color:{WARM};letter-spacing:-0.5px;">Beyond technology. Towards <span style="color:{LIME};">meaningful outcomes.</span></h2>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td width="3" bgcolor="{LIME}" style="width:3px;background:{LIME};font-size:0;">&nbsp;</td><td style="padding-left:20px;">
<p style="margin:0 0 16px 0;font-family:{BF};font-size:16px;line-height:26px;color:#D5DADD;">At VARNIO, we believe technology should solve meaningful business problems.</p>
<p style="margin:0 0 16px 0;font-family:{BF};font-size:16px;line-height:26px;color:#D5DADD;">Our growing ecosystem strengthens our ability to explore, design and deliver solutions that help organisations operate smarter, scale confidently and innovate with purpose.</p>
<p style="margin:0 0 16px 0;font-family:{BF};font-size:16px;line-height:26px;color:#D5DADD;">We don&rsquo;t believe in technology for technology&rsquo;s sake.</p>
<p style="margin:0;font-family:{HF};font-size:20px;line-height:28px;font-weight:800;color:{LIME};">We believe in building what matters.</p>
</td></tr></table></td></tr>

<!-- E. V3 -->
<tr><td bgcolor="{GRA}" style="background:{GRA};padding:40px 28px;">
{label('The next chapter')}
<h2 style="margin:0 0 18px 0;font-family:{HF};font-size:26px;line-height:32px;font-weight:800;color:{WARM};">Something bigger is taking shape.</h2>
<img src="{A('v3-progress.gif')}" width="544" alt="VARNIO V3 in progress: ecosystem showcase and Careers, launching towards the end of December 2026." style="display:block;border:0;width:100%;max-width:544px;height:auto;margin:0 0 20px 0;">
<p style="margin:0 0 12px 0;font-family:{HF};font-size:17px;line-height:25px;font-weight:800;color:{WARM};">VARNIO V3 is on its way.</p>
<p style="margin:0 0 12px 0;font-family:{BF};font-size:15px;line-height:24px;color:#D5DADD;">Our next website experience is scheduled to launch towards the end of December 2026, bringing a dedicated ecosystem showcase and a new Careers experience.</p>
<p style="margin:0;font-family:{BF};font-size:15px;line-height:24px;color:#D5DADD;">More about our growing technology ecosystem, capabilities and opportunities is coming soon.</p>
</td></tr>

<!-- F. CONVERSION -->
<tr><td bgcolor="{BLK}" style="background:{BLK};padding:48px 28px 44px 28px;border-top:1px solid {LN};">
<img src="{A('cta-rings.gif')}" width="544" alt="" style="display:block;border:0;width:100%;max-width:544px;height:auto;margin:0 0 26px 0;">
<h2 style="margin:0 0 16px 0;font-family:{HF};font-size:36px;line-height:42px;font-weight:800;color:{WARM};letter-spacing:-0.5px;">Have a challenge <span style="color:{LIME};">worth solving?</span></h2>
<p style="margin:0 0 14px 0;font-family:{BF};font-size:16px;line-height:26px;color:#D5DADD;">Whether you&rsquo;re exploring AI adoption, modernising business operations, strengthening your data capabilities or building a new digital solution, we&rsquo;d love to hear what you&rsquo;re working on.</p>
<p style="margin:0 0 26px 0;font-family:{HF};font-size:18px;line-height:26px;font-weight:800;color:{WARM};">Let&rsquo;s explore how VARNIO can help.</p>
<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td style="padding:0 0 12px 0;">{btn('LET&rsquo;S TALK BUSINESS',MAIL,LIME,BLK,LIME)}</td></tr>
<tr><td style="padding:0 0 24px 0;">{btn('BOOK A SLOT',BOOK,BLK,WARM,'#4A524A','13px 24px')}&nbsp;{btn('EXPLORE VARNIO',SITE,BLK,WARM,'#4A524A','13px 24px')}</td></tr></table>
<p style="margin:0;font-family:{BF};font-size:15px;line-height:25px;color:#C4CBD0;">Email: <a href="{MAIL}" style="color:{LIME};font-weight:700;">{EMAIL}</a><br>Website: <a href="{SITE}" target="_blank" style="color:{LIME};font-weight:700;">varnio.co.in</a><br>Book a slot: <a href="{BOOK}" target="_blank" style="color:{LIME};font-weight:700;">calendar.app.google/U5Lz2ktiA81wtvpT9</a></p>
</td></tr>

<!-- G. SIGNATURE / FOOTER -->
<tr><td bgcolor="{BLK}" style="background:{BLK};padding:40px 28px 10px 28px;">
<a href="{SITE}" target="_blank"><img src="{A('varnio-logo.png')}" width="200" alt="VARNIO. Complexity, clarified." style="display:block;border:0;width:200px;height:auto;margin:0 0 22px 0;"></a>
<p style="margin:0 0 4px 0;font-family:{HF};font-size:14px;line-height:21px;font-weight:800;color:{WARM};">VARNIO Tech Consulting Firm Pvt. Ltd.</p>
<p style="margin:0 0 14px 0;font-family:{MF};font-size:12px;letter-spacing:1px;color:{LIME};">Complexity, clarified.</p>
<p style="margin:0;font-family:{BF};font-size:14px;line-height:23px;color:#C4CBD0;">Website: <a href="{SITE}" target="_blank" style="color:{LIME};">https://varnio.co.in/</a><br>Email: <a href="mailto:{EMAIL}" style="color:{LIME};">{EMAIL}</a><br>LinkedIn: <a href="{LI}" target="_blank" style="color:{LIME};">linkedin.com/company/varnio-tech</a></p>
</td></tr>
<tr><td bgcolor="{BLK}" style="background:{BLK};padding:18px 28px 36px 28px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td height="3" bgcolor="{LIME}" style="height:3px;background:{LIME};font-size:0;line-height:0;">&nbsp;</td></tr></table>
<p style="margin:18px 0 8px 0;font-family:{BF};font-size:12px;line-height:19px;color:{SEC};">You are receiving this email because you have previously connected with VARNIO. Google Cloud, Atlassian, OpenAI, Snowflake and monday.com are trademarks of their respective owners; their mention here does not imply endorsement by, or any joint offering with, those companies.</p>
<p style="margin:0;font-family:{BF};font-size:12px;line-height:19px;color:{SEC};">VARNIO Tech Consulting Firm Pvt. Ltd. &middot; [REGISTERED_OFFICE_ADDRESS]<br><a href="[UNSUBSCRIBE_LINK]" style="color:{SEC};text-decoration:underline;">Unsubscribe</a> &middot; Sent to {{{{First_Name}}}} at {{{{Company_Name}}}}</p>
</td></tr>

</table></td></tr></table>
</body></html>'''
open(OUT,'w',encoding='utf-8').write(html)
print(OUT,len(html.encode())//1024,'KB')
