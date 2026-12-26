"""Writes index.html and the case pages. Text is (Portuguese, English) pairs. Run: python3 build.py (writes into website/)"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent / 'website'
CONTACT = 'https://www.linkedin.com/in/maizergomes'

def t(tag, pt, en, attrs=''):
    return f'<{tag}{" " + attrs if attrs else ""} data-en="{escape(en)}">{escape(pt, quote=False)}</{tag}>'

def ticks(*items):
    return '<ul class="ticks">' + ''.join(t('li', *i) for i in items) + '</ul>'

def boxes(*items):
    return '<div class="grid">' + ''.join(f'<div class="box">{t("h3", *h)}{t("p", *p)}</div>' for h, p in items) + '</div>'

def fig(base, name, caption, w=1100, h=773):
    return f'<figure><img class="frame" src="{base}img/{name}.jpg" width="{w}" height="{h}" loading="lazy" alt="{escape(caption[0])}">{t("figcaption", *caption)}</figure>'

def stats(*items):
    return '<div class="stats">' + ''.join(f'<div><b>{n}</b>{t("span", *l)}</div>' for n, l in items) + '</div>'

def section(cls, ident, eyebrow, title, body):
    return f'<section class="{cls}" id="{ident}"><div class="wrap">{t("span", *eyebrow, attrs=chr(99)+"lass=\"eyebrow\"")}{t("h2", *title)}{body}</div></section>\n'

def page(path, title, description, body):
    base = '../' * path.count('/')
    home = base or './'
    nav = ''.join(t('a', pt, en, f'href="{base}{"" if base else ""}index.html#{a}"') if base else t('a', pt, en, f'href="#{a}"') for a, pt, en in [
        ('produto', 'Produto', 'Product'), ('admin', 'Gestão', 'Management'), ('social', 'Redes sociais', 'Social media'), ('clientes', 'Clientes', 'Clients')])
    html = f'''<!doctype html>
<html lang="pt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<link rel="icon" href="{base}img/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="{base}style.css">
</head>
<body>
<header><nav class="wrap"><a class="brand" href="{home}"><img src="{base}img/mark.svg" width="40" height="40" alt=""><span>eKu<b>Events</b></span></a>{nav}<button id="lang" type="button">English</button></nav></header>
<main>
{body}</main>
<footer><div class="wrap">© 2026 eKuEvents · eKutiva Solutions, Maputo · <a href="{CONTACT}">LinkedIn</a></div></footer>
<script src="{base}lang.js"></script>
</body>
</html>
'''
    (ROOT / path).write_text(html)

def cta(pt, en):
    return f'<section class="dark" id="contacto"><div class="wrap">{t("h2", pt, en)}{t("p", "Diga-nos as datas, o número de participantes e os serviços. Preparamos uma demonstração à medida do seu evento.", "Tell us the dates, the number of participants and the services. We will prepare a demonstration shaped to your event.", "class=\"lead\"")}{t("a", "Pedir uma demonstração", "Request a demonstration", f"class=\"button\" href=\"{CONTACT}\"")}</div></section>\n'

# ---------- product page ----------
def home():
    b = ''
    hero = (t('span', 'Jogos · Festivais · Conferências · Acampamentos', 'Games · Festivals · Conferences · Camps', 'class="eyebrow"')
            + t('h1', 'O seu evento, sob controlo.', 'Your event, under control.')
            + t('p', 'Do primeiro crachá ao último resultado: acessos, refeições e serviços no terreno, gestão num só painel, um site público ao vivo e publicações automáticas nas redes sociais.', 'From the first badge to the last result: access, meals and services in the field, management in one panel, a live public website and automatic social media posts.', 'class="lead"')
            + t('a', 'Pedir uma demonstração', 'Request a demonstration', f'class="button" href="{CONTACT}"')
            + t('a', 'Ver um caso real', 'See a real case', 'class="button ghost" href="casos/maputo-2026/"'))
    b += f'<section><div class="wrap split"><div>{hero}</div><img class="frame" src="img/web-medals.jpg" width="1100" height="773" alt="Quadro de medalhas ao vivo"></div></section>\n'
    b += section('dark', 'numeros', ('Primeiro evento', 'First event'), ('Já usado num evento internacional', 'Already used at an international event'),
        stats(('11', ('delegações', 'delegations')), ('15', ('modalidades', 'sports')), ('15', ('locais', 'venues')), ('1 000+', ('provas no programa', 'events on the programme'))))
    b += section('', 'produto', ('Porquê eKuEvents', 'Why eKuEvents'), ('Menos filas, menos papel, menos dúvidas', 'Fewer queues, less paper, fewer doubts'), boxes(
        (('Ninguém passa duas vezes', 'No one gets in twice'), ('Cada crachá é verificado na hora. O ecrã diz autorizado ou recusado, e porquê.', 'Every badge is checked on the spot. The screen says authorised or refused, and why.')),
        (('Números no momento', 'Numbers as it happens'), ('A organização vê quantas pessoas foram servidas, onde e quando, sem esperar pelo fim do dia.', 'Organisers see how many people were served, where and when, without waiting for the end of the day.')),
        (('Excepções com responsável', 'Accountable exceptions'), ('Um supervisor autoriza com PIN e fica registado quem, quando e porquê.', 'A supervisor authorises with a PIN, and who, when and why are recorded.')),
        (('Resultados de confiança', 'Results people trust'), ('Quem introduz não é quem aprova. As correcções ficam registadas.', 'The person who enters is not the person who approves. Corrections are recorded.')),
        (('Público informado', 'An informed public'), ('Calendário, resultados e medalhas no telemóvel de qualquer pessoa, sem registo.', 'Schedule, results and medals on anyone\'s phone, with no sign-up.')),
        (('Relatórios prontos', 'Reports ready'), ('Exportação para Excel e PDF para a organização, parceiros e patrocinadores.', 'Excel and PDF exports for organisers, partners and sponsors.'))))
    how = boxes(
        (('1. Antes', '1. Before'), ('Importe a lista de participantes, emita os crachás, defina refeições, pontos de serviço, equipas e programa.', 'Import the participant list, issue badges, set up meals, service points, teams and schedule.')),
        (('2. Durante', '2. During'), ('As equipas lêem crachás no terreno. A central acompanha filas, equipamentos e incidentes. O público segue ao vivo.', 'Teams scan badges in the field. Control room follows queues, devices and incidents. The public follows live.')),
        (('3. Depois', '3. After'), ('Relatórios, historial por participante e exportação dos dados em formato aberto.', 'Reports, history per participant and data export in an open format.')))
    b += section('white', 'como', ('Como funciona', 'How it works'), ('Antes, durante e depois', 'Before, during and after'), how)
    field = '<div class="split"><div>' + ticks(
        ('Leitura por câmara ou NFC, num terminal portátil com impressora', 'Camera or NFC reading, on a handheld with a printer'),
        ('Refeições, incluindo refeições para levar', 'Meals, including takeaway meals'),
        ('Gelo para equipas médicas e registo do que chega dos fornecedores', 'Ice for medical teams and a record of what suppliers deliver'),
        ('Lavandaria com etiquetas, do saco entregue ao saco recolhido', 'Laundry with labels, from bag dropped off to bag collected'),
        ('Fotografias do terreno que seguem directas para as notícias', 'Field photos that go straight into the news'),
        ('Resultados e marcador ao vivo a partir do recinto', 'Results and live scores from the venue'),
        ('Modo quiosque e saída protegida por PIN', 'Kiosk mode with a PIN-protected exit')) + '</div><div>' + fig('', 'autorizado', ('Autorizado', 'Authorised'), 462, 1000) + '</div></div>'
    b += section('', 'terreno', ('No terreno', 'In the field'), ('Uma aplicação que qualquer operador aprende em minutos', 'An app any operator learns in minutes'), field)
    admin = t('p', 'Um único painel para preparar o evento, acompanhar o dia e prestar contas. Cada utilizador vê apenas o que o seu perfil permite.', 'A single panel to prepare the event, follow the day and account for it. Each user sees only what their role allows.', 'class="lead"') + boxes(
        (('Participantes e crachás', 'Participants and badges'), ('Importação de Excel, emissão, anulação e reemissão, historial de cada pessoa e junção de registos duplicados.', 'Excel import, issue, revoke and reissue, each person\'s history and merging of duplicate records.')),
        (('Operações ao vivo', 'Live operations'), ('Painel do turno, estado de cada terminal (bateria, papel, ligação), filas, alertas e incidentes com fotografia.', 'Shift board, status of each handheld (battery, paper, connection), queues, alerts and incidents with photos.')),
        (('Programa e competições', 'Schedule and competitions'), ('Modalidades, recintos, delegações e programa importado de um ficheiro, com verificação antes de gravar.', 'Sports, venues, delegations and a schedule imported from a file, checked before saving.')),
        (('Notícias e páginas', 'News and pages'), ('Publique em duas línguas, agende e partilhe nas redes com um interruptor.', 'Publish in two languages, schedule, and share to social media with one switch.')),
        (('Relatórios', 'Reports'), ('Refeições, recusas, excepções, gelo, lavandaria e e-mails, com gráficos, filtros e exportação.', 'Meals, refusals, exceptions, ice, laundry and e-mail, with charts, filters and export.')),
        (('Segurança e auditoria', 'Security and audit'), ('Perfis e permissões, verificação em dois passos, registo de quem fez o quê e folhas de contingência para quando algo falha.', 'Roles and permissions, two-step sign-in, a record of who did what, and contingency sheets for when something fails.')))
    b += section('white', 'admin', ('Gestão', 'Management'), ('A sala de controlo do evento', 'The event control room'), admin)
    site = t('p', 'Um site com a identidade do seu evento, que se instala no telemóvel como uma aplicação.', 'A website with your event\'s identity, installable on a phone like an app.', 'class="lead"') + '<div class="split"><div>' + ticks(
        ('Português e inglês', 'Portuguese and English'), ('Ao vivo: o que decorre agora e o que vem a seguir', 'Live: what is on now and what is next'),
        ('Quadro de medalhas e corrida das medalhas, dia a dia', 'Medal table and the medal race, day by day'), ('Classificações e quadro eliminatório calculados sozinhos', 'Standings and knockout brackets calculated automatically'),
        ('Página de cada delegação, modalidade e recinto', 'A page for each delegation, sport and venue'), ('Jogos no calendário do telemóvel com um toque', 'Matches in the phone calendar with one tap'),
        ('Pesquisa e subscrição de notícias por e-mail', 'Search and news subscription by e-mail')) + '</div><img class="frame" style="max-width:320px;margin:0 auto" src="img/web-mobile.jpg" width="500" height="1000" loading="lazy" alt="O site no telemóvel"></div>'
    b += section('', 'site', ('Site público', 'Public website'), ('O seu evento, visto em todo o lado', 'Your event, seen everywhere'), site)
    post = ('<div class="post"><header><img src="img/mark.svg" alt="">' + t('strong', 'O seu evento', 'Your event') + '</header><div class="card">'
            + t('span', 'Resultado oficial · Futebol', 'Official result · Football') + '<strong>Norte 2 – 1 Sul</strong>' + t('span', 'Final', 'Final') + '</div>' + t('p', '#OSeuEvento', '#YourEvent') + '</div>')
    social = '<div class="split"><div>' + t('p', 'Um resultado é aprovado e, sem ninguém tocar no telemóvel, já está nas redes, com uma imagem com a marca do evento.', 'A result is approved and, without anyone touching a phone, it is already on social media, with an image carrying the event brand.', 'class="lead"') + ticks(
        ('Facebook, Instagram, LinkedIn e X', 'Facebook, Instagram, LinkedIn and X'), ('Imagem gerada para cada resultado, jogo ou pódio', 'An image generated for every result, match or podium'),
        ('Escolha: todos os resultados, só finais e medalhas, ou nenhum', 'Choose: every result, only finals and medals, or none'), ('Notícias partilhadas ao publicar', 'News shared on publishing'),
        ('Hashtags do evento e da modalidade', 'Event and sport hashtags'), ('Estado de cada publicação e repetição das que falharem', 'Status of each post, with retry for failures'),
        ('Uma correcção nunca é publicada duas vezes', 'A correction is never posted twice')) + '</div><figure>' + post + t('figcaption', 'Exemplo ilustrativo', 'Illustrative example') + '</figure></div>'
    b += section('dark', 'social', ('Redes sociais', 'Social media'), ('As suas redes publicam sozinhas', 'Your channels post themselves'), social)
    case = ('<div class="split"><a href="casos/maputo-2026/"><img class="frame" src="img/web-home.jpg" width="1100" height="773" loading="lazy" alt="Site dos Jogos da Juventude em Maputo"></a><div>'
            + t('h3', 'Jogos da Juventude da Região 5 da AUSC', 'AUSC Region 5 Youth Games') + t('p', 'Maputo, Dezembro de 2026. Refeições, serviços, 15 modalidades, site em duas línguas e redes sociais automáticas.', 'Maputo, December 2026. Meals, services, 15 sports, a two-language website and automatic social media.')
            + t('a', 'Ler o caso', 'Read the case', 'class="button" href="casos/maputo-2026/"') + '</div></div>')
    b += section('white', 'clientes', ('Clientes', 'Clients'), ('Quem usa o eKuEvents', 'Who uses eKuEvents'), case)
    faq = ''.join(f'<details>{t("summary", *q)}{t("p", *a)}</details>' for q, a in [
        (('Serve para eventos que não são desportivos?', 'Does it work for non-sport events?'), ('Sim. Os crachás, serviços e notícias servem qualquer evento. Os resultados e medalhas usam-se quando há competição.', 'Yes. Badges, services and news suit any event. Results and medals are used when there is competition.')),
        (('Precisa de Internet?', 'Does it need Internet?'), ('Os terminais precisam de ligação para validar cada leitura. Sem rede, há um procedimento de contingência em papel que depois é registado no sistema.', 'Handhelds need a connection to validate each scan. Without one, there is a paper contingency procedure that is entered into the system afterwards.')),
        (('De quem são os dados?', 'Who owns the data?'), ('Do organizador, que os pode exportar no fim do evento.', 'The organiser, who can export it at the end of the event.')),
        (('Pode ter a identidade do nosso evento?', 'Can it carry our event identity?'), ('Sim. O site e os materiais são preparados com o nome, o logótipo e as cores do evento.', 'Yes. The website and materials are prepared with the event name, logo and colours.'))])
    b += section('', 'perguntas', ('Perguntas', 'Questions'), ('Perguntas frequentes', 'Frequently asked questions'), faq)
    b += cta('Vamos preparar o seu evento', 'Let us prepare your event')
    page('index.html', 'eKuEvents · Gestão de eventos: acessos, resultados, site ao vivo e redes sociais', 'Crachás, acessos, refeições, resultados ao vivo, site público e redes sociais automáticas para eventos.', b)

# ---------- case: Maputo 2026 ----------
def maputo():
    base = '../../'
    b = ('<section><div class="wrap">' + t('span', 'Caso · Desporto', 'Case · Sport', 'class="eyebrow"') + t('h1', 'Jogos da Juventude em Maputo', 'Youth Games in Maputo')
         + t('p', 'Jogos da Juventude da Região 5 da AUSC, 3 a 13 de Dezembro de 2026, em Maputo.', 'AUSC Region 5 Youth Games, 3 to 13 December 2026, in Maputo.', 'class="lead"')
         + t('a', 'Visitar o site do evento', 'Visit the event website', 'class="button" href="https://auscregion5maputo2026.co.mz"') + '</div></section>\n')
    b += section('dark', 'numeros', ('Em números', 'In numbers'), ('Os Jogos no site', 'The Games on the website'), stats(
        ('11', ('dias de competição', 'days of competition')), ('11', ('delegações', 'delegations')), ('15', ('modalidades', 'sports')), ('15', ('locais', 'venues')),
        ('1 000+', ('provas no programa', 'events on the programme')), ('680+', ('medalhas no quadro', 'medals on the table'))))
    story = boxes(
        (('O desafio', 'The challenge'), ('Atletas, oficiais e voluntários servidos em vários locais, e resultados de muitas modalidades a sair ao mesmo tempo.', 'Athletes, officials and volunteers served at several places, and results from many sports arriving at once.')),
        (('A solução', 'The solution'), ('Crachás lidos em terminais portáteis, um painel para a organização, um site público em português e inglês e publicação automática nas redes.', 'Badges read on handhelds, a panel for the organisers, a public website in Portuguese and English and automatic social posting.')),
        (('O resultado', 'The outcome'), ('Os serviços foram controlados por crachá e o público seguiu os resultados e as medalhas pelo telemóvel.', 'Services were controlled by badge and the public followed results and medals on their phones.')))
    b += section('', 'historia', ('A história', 'The story'), ('Do refeitório ao pódio', 'From the dining hall to the podium'), story)
    gallery = '<div class="split">' + fig(base, 'web-home', ('Página inicial com as notícias do dia', 'Home page with the news of the day')) + fig(base, 'web-medals', ('Quadro de medalhas', 'Medal table')) + '</div>'
    b += section('white', 'imagens', ('Imagens', 'Pictures'), ('O site durante os Jogos', 'The website during the Games'), gallery)
    b += cta('Quer o mesmo no seu evento?', 'Want the same at your event?')
    page('casos/maputo-2026/index.html', 'Jogos da Juventude em Maputo · Caso eKuEvents', 'Como o eKuEvents apoiou os Jogos da Juventude da Região 5 em Maputo, em números e imagens.', b)

home()
maputo()
