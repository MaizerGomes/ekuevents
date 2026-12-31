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
        ('festas', 'Festas', 'Parties'), ('casamentos', 'Casamentos', 'Weddings'), ('bilhetes', 'Bilhetes', 'Tickets'), ('telemovel', 'Pagamentos', 'Payments'), ('admin', 'Gestão', 'Management'), ('clientes', 'Clientes', 'Clients')])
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
<script src="{base}site.js"></script>
</body>
</html>
'''
    (ROOT / path).write_text(html)

def cta(pt, en):
    return f'<section class="dark" id="contacto"><div class="wrap">{t("h2", pt, en)}{t("p", "Diga-nos as datas, o número de participantes e os serviços. Preparamos uma demonstração à medida do seu evento.", "Tell us the dates, the number of participants and the services. We will prepare a demonstration shaped to your event.", "class=\"lead\"")}{t("a", "Pedir uma demonstração", "Request a demonstration", f"class=\"button\" href=\"{CONTACT}\"")}</div></section>\n'

def ticker(*words):
    row = ''.join(t('span', *w) for w in words)
    return f'<div class="ticker" aria-hidden="true"><div>{row}{row}</div></div>\n'

def tabs(name, *items):
    """CSS-only tabs: items are (key, (label_pt, label_en), body_html). The first one starts open."""
    inputs = ''.join(f'<input type="radio" name="{name}" id="{name}-{k}"{" checked" if i == 0 else ""}>' for i, (k, _, _) in enumerate(items))
    labels = '<div class="labels">' + ''.join(t('label', *l, f'for="{name}-{k}"') for k, l, _ in items) + '</div>'
    panels = '<div class="panels">' + ''.join(f'<div class="panel {name}-{k}">{body}</div>' for k, _, body in items) + '</div>'
    return f'<div class="tabs">{inputs}{labels}{panels}</div>'

def mock(head, rows, foot, cls='live'):
    """An illustrative phone-style card: head (pt, en), rows of ((pt, en), value), foot (pt, en)."""
    body = ''.join(f'<div>{t("span", *k)}<b>{escape(v)}</b></div>' for k, v in rows)
    return f'<figure><div class="post {cls}"><header><img src="img/mark.svg" alt="">{t("strong", *head)}</header><div class="rows">{body}</div>{t("p", *foot)}</div>{t("figcaption", "Exemplo ilustrativo", "Illustrative example")}</figure>'

def browser(url, inner):
    return f'<div class="browser"><div class="bar"><i></i><i></i><i></i><span>{escape(url)}</span></div><div class="screen">{inner}</div></div>'

def qr():
    # a fixed QR-like pattern, drawn as SVG squares (illustrative, not a real code)
    import random
    r = random.Random(7)
    cells = [(x, y) for x in range(21) for y in range(21) if r.random() < 0.45]
    for cx, cy in ((0, 0), (14, 0), (0, 14)):
        cells = [c for c in cells if not (cx <= c[0] < cx + 7 and cy <= c[1] < cy + 7)]
        cells += [(cx + i, cy + j) for i in range(7) for j in range(7) if i in (0, 6) or j in (0, 6) or (2 <= i <= 4 and 2 <= j <= 4)]
    rects = ''.join(f'<rect x="{x}" y="{y}" width="1" height="1"/>' for x, y in cells)
    return f'<svg class="qr" viewBox="-1 -1 23 23" aria-hidden="true"><rect x="-1" y="-1" width="23" height="23" fill="#fff"/><g fill="#101014">{rects}</g></svg>'

def mock_party():
    tiers = ''.join(f'<div class="tier">{t("span", *n)}<b>{p}</b>{t("small", *note)}</div>' for n, p, note in [
        (('Normal', 'Standard'), '500 MT', ('Últimos 40', 'Last 40')), (('VIP', 'VIP'), '1 500 MT', ('Bar exclusivo', 'Private bar')), (('Mesa 6 pessoas', 'Table for 6'), '12 000 MT', ('Garrafa incluída', 'Bottle included'))])
    return ('<div class="m m-party"><div class="top"><b>NOITE ÂMBAR</b>' + t('span', 'Lineup · Bilhetes · Mesas', 'Lineup · Tickets · Tables') + '</div><div class="cols"><div>'
            + t('span', 'Sáb, 9 Jan · 22h00 · Maputo', 'Sat, 9 Jan · 10 pm · Maputo', 'class="when"') + '<h4>Noite Âmbar</h4>'
            + '<div class="chips"><span>DJ Mel</span><span>Kota B</span><span>Banda Lume</span></div><div class="tiers">' + tiers + '</div>'
            + t('span', 'Comprar bilhete', 'Buy ticket', 'class="btn"') + '</div><div class="side">'
            + '<div class="card">' + t('small', 'Pedir música · 50 MT', 'Request a song · 50 MT') + t('b', 'Na fila: 4 pedidos', 'In the queue: 4 requests') + '</div>'
            + '<div class="card">' + t('small', 'Vaquinha da mesa 7', 'Table 7 kitty') + '<b>8 400 MT</b><i style="--w:70%"></i></div>'
            + '<div class="card">' + t('small', 'No ecrã gigante', 'On the big screen') + t('b', 'Parabéns, Nádia! 🎉', 'Happy birthday, Nádia! 🎉') + '</div></div></div></div>')

def mock_wedding():
    count = ''.join(f'<div><b>{n}</b>{t("small", *l)}</div>' for n, l in [('46', ('dias', 'days')), ('06', ('horas', 'hours')), ('12', ('min', 'min'))])
    cards = ''.join(f'<div>{t("small", *a)}{t("b", *b)}</div>' for a, b in [
        (('Cerimónia', 'Ceremony'), ('15h00', '3 pm')), (('Copo-d\'água', 'Reception'), ('18h00', '6 pm')), (('Presentes', 'Gifts'), ('Lista e envelope', 'List and envelope'))])
    return ('<div class="m m-wed"><div class="top"><b>A &amp; T</b>' + t('span', 'O dia · Confirmar · Presentes · Fotos', 'The day · RSVP · Gifts · Photos') + '</div>'
            + t('span', 'Vamos casar', 'We are getting married', 'class="when"') + '<h4>Ana <em>&amp;</em> Tomás</h4>'
            + t('p', 'Sábado, 13 de Fevereiro de 2027 · Maputo', 'Saturday, 13 February 2027 · Maputo') + f'<div class="count">{count}</div>'
            + '<div class="rsvp">' + t('span', 'Confirmo presença', 'I will be there', 'class="btn"') + t('span', 'Não posso ir', 'I can\'t come', 'class="btn ghost"') + '</div>'
            + f'<div class="cards">{cards}</div></div>')

def mock_conf():
    agenda = ''.join(f'<li><b>{h}</b>{t("span", *x)}</li>' for h, x in [
        ('09:00', ('Abertura', 'Opening')), ('10:30', ('Pagamentos móveis em Moçambique', 'Mobile payments in Mozambique')), ('14:00', ('Painel: dados e privacidade', 'Panel: data and privacy')), ('16:30', ('Networking e expositores', 'Networking and exhibitors'))])
    return ('<div class="m m-conf"><div class="top"><b>FÓRUM DIGITAL</b>' + t('span', 'Agenda · Oradores · Inscrição', 'Agenda · Speakers · Register') + '</div><div class="cols"><div>'
            + t('span', '18 e 19 de Março de 2027 · Maputo', '18 and 19 March 2027 · Maputo', 'class="when"') + '<h4>Fórum Digital Maputo</h4>'
            + '<div class="nums">' + ''.join(f'<div><b>{n}</b>{t("small", *l)}</div>' for n, l in [('40', ('oradores', 'speakers')), ('12', ('sessões', 'sessions')), ('800', ('lugares', 'seats'))]) + '</div>'
            + f'<ul class="agenda">{agenda}</ul></div><div class="badge">' + t('small', 'Crachá', 'Badge') + '<b>Helena M.</b>' + t('span', 'Oradora · Dia 1 e 2', 'Speaker · Days 1 and 2') + qr() + '</div></div></div>')

def mock_gala():
    rows = ''.join(f'<div>{t("small", *a)}{t("b", *b)}</div>' for a, b in [
        (('Convite', 'Invitation'), ('N.º 0142', 'No. 0142')), (('Mesa', 'Table'), ('Honra 2', 'Honour 2')), (('Traje', 'Dress code'), ('Gala', 'Black tie')), (('Protocolo', 'Protocol'), ('Confirmado', 'Confirmed'))])
    return ('<div class="m m-gala"><div class="top"><b>GALA DE MÉRITO</b>' + t('span', 'Programa · Convidados · Acesso', 'Programme · Guests · Access') + '</div><div class="cols"><div>'
            + t('span', 'Sexta, 26 de Fevereiro de 2027 · 19h30', 'Friday, 26 February 2027 · 7.30 pm', 'class="when"') + '<h4>Gala de Mérito 2027</h4>'
            + t('p', 'Uma noite para reconhecer quem fez a diferença.', 'An evening to honour those who made a difference.')
            + f'<div class="rows">{rows}</div>' + t('span', 'Mostrar convite à entrada', 'Show invitation at the door', 'class="btn"') + '</div><div class="pass">' + qr() + t('small', 'Válido para 1 pessoa', 'Valid for 1 person') + '</div></div></div>')

def hero_slider():
    slides = [
        ('festa', ('Festa', 'Party'), 'noite-ambar · bilhetes', mock_party()),
        ('casamento', ('Casamento', 'Wedding'), 'ana-e-tomas · convite', mock_wedding()),
        ('desporto', ('Desporto', 'Sport'), 'auscregion5maputo2026.co.mz · medalhas', '<img src="img/web-medals.jpg" width="1100" height="773" alt="Quadro de medalhas dos Jogos da Juventude">'),
        ('conferencia', ('Conferência', 'Conference'), 'forum-digital · agenda', mock_conf()),
        ('gala', ('Gala', 'Gala'), 'gala-de-merito · convite', mock_gala())]
    track = ''.join(f'<div class="slide" id="s-{k}" role="group" aria-label="{escape(l[0])}">{browser(u, body)}</div>' for k, l, u, body in slides)
    dots = ''.join(t('button', *l, f'type="button" class="dot" data-i="{i}" aria-current="{"true" if i == 0 else "false"}"') for i, (k, l, u, b) in enumerate(slides))
    return ('<div class="slider" aria-roledescription="carousel" aria-label="Exemplos de páginas por tipo de evento">'
            f'<div class="slides" tabindex="0">{track}</div><div class="ctrl">{dots}<span class="arrows"><button type="button" class="prev" aria-label="Anterior">‹</button><button type="button" class="next" aria-label="Seguinte">›</button></span></div>'
            + t('p', 'Exemplos ilustrativos. O desporto é o site real dos Jogos da Juventude.', 'Illustrative examples. Sport is the real Youth Games website.', 'class="note"') + '</div>')

# ---------- product page ----------
def home():
    b = ''
    hero = (t('span', 'Festas · Casamentos · Desporto · Conferências', 'Parties · Weddings · Sport · Conferences', 'class="eyebrow"')
            + t('h1', 'O seu evento, sob controlo.', 'Your event, under control.')
            + t('p', 'Do convite ou do primeiro bilhete ao fecho das contas: entradas, pagamentos com o telemóvel ou a pulseira, USSD para qualquer telemóvel, festas onde o público participa, casamentos sem papel, transmissão ao vivo, galeria de fotografias, resultados ao vivo e redes sociais automáticas.', 'From the invitation or the first ticket to the final accounts: entry, payment by phone or wristband, USSD for any phone, parties where the crowd takes part, paper-free weddings, live streaming, a photo gallery, live results and automatic social media.', 'class="lead"')
            + t('a', 'Pedir uma demonstração', 'Request a demonstration', f'class="button" href="{CONTACT}"')
            + t('a', 'Ver um caso real', 'See a real case', 'class="button ghost" href="casos/maputo-2026/"'))
    b += f'<section><div class="wrap split"><div>{hero}</div>{hero_slider()}</div></section>\n'
    b += ticker(('Festas', 'Parties'), ('Festivais', 'Festivals'), ('Casamentos', 'Weddings'), ('Lobolos', 'Lobolos'), ('Aniversários', 'Birthdays'), ('Baptizados', 'Christenings'),
                ('Concertos', 'Concerts'), ('Galas', 'Galas'), ('Jogos', 'Games'), ('Torneios', 'Tournaments'), ('Conferências', 'Conferences'), ('Feiras', 'Fairs'))
    b += section('dark', 'numeros', ('Primeiro evento', 'First event'), ('Já usado num evento internacional', 'Already used at an international event'),
        stats(('11', ('delegações', 'delegations')), ('15', ('modalidades', 'sports')), ('13', ('locais', 'venues')), ('684', ('medalhas atribuídas', 'medals awarded'))))

    def panel(lead, items, href, more):
        return t('p', *lead, 'class="lead"') + ticks(*items) + t('a', *more, f'class="button" href="#{href}"')
    b += section('white', 'eventos', ('Para quem', 'Who it is for'), ('Escolha o seu evento', 'Pick your event'), tabs('ev',
        ('festa', ('Festas e festivais', 'Parties and festivals'), panel(
            ('A noite inteira num só sistema, e o público a participar do telemóvel.', 'The whole night in one system, with the crowd taking part from their phones.'),
            [('Bilhetes, promoters e mesas VIP', 'Tickets, promoters and VIP tables'), ('Pedidos ao DJ e dedicatórias no ecrã gigante', 'Requests to the DJ and shout-outs on the big screen'),
             ('Vaquinha do grupo para a mesa ou a garrafa', 'A group kitty for the table or the bottle'), ('Contas da noite fechadas antes de sair', 'The night\'s accounts closed before you leave')],
            'festas', ('Ver as festas', 'See parties'))),
        ('casa', ('Casamentos e privados', 'Weddings and private'), panel(
            ('Casamentos, lobolos, noivados, aniversários e baptizados, do convite ao obrigado.', 'Weddings, lobolos, engagements, birthdays and christenings, from invitation to thank-you.'),
            [('Convite digital por WhatsApp, SMS ou e-mail', 'Digital invitation by WhatsApp, SMS or e-mail'), ('Confirmações, acompanhantes e restrições alimentares', 'RSVPs, plus-ones and dietary needs'),
             ('Plano de mesas e entrada com QR', 'Seating plan and QR entry'), ('Presentes e envelope digital', 'Gifts and a digital envelope')],
            'casamentos', ('Ver os casamentos', 'See weddings'))),
        ('desp', ('Desporto', 'Sport'), panel(
            ('Provado nos Jogos da Juventude da AUSC: do refeitório ao pódio.', 'Proven at the AUSC Youth Games: from the dining hall to the podium.'),
            [('Lugares marcados, passes de época e acreditação', 'Assigned seats, season passes and accreditation'), ('Marcador ao vivo, classificações e quadros eliminatórios', 'Live scores, standings and knockout brackets'),
             ('Quadro de medalhas no telemóvel de todos', 'Medal table on everyone\'s phone'), ('Resultados publicados sozinhos nas redes', 'Results posted to social media on their own')],
            'clientes', ('Ver o caso real', 'See the real case'))),
        ('conf', ('Conferências e feiras', 'Conferences and fairs'), panel(
            ('Inscrições, crachás e serviços controlados, com relatórios para os parceiros.', 'Registration, badges and services under control, with reports for partners.'),
            [('Inscrições e crachás impressos ou no telemóvel', 'Registration and badges, printed or on the phone'), ('Agenda, salas e expositores', 'Agenda, rooms and exhibitors'),
             ('Refeições e serviços lidos por crachá', 'Meals and services scanned by badge'), ('Leads dos expositores e relatórios para patrocinadores', 'Exhibitor leads and sponsor reports')],
            'admin', ('Ver a gestão', 'See management'))),
        ('inst', ('Institucionais e galas', 'Institutional and galas'), panel(
            ('Convidados de honra, protocolo e acessos por zona, sem listas em papel.', 'Guests of honour, protocol and access by zone, with no paper lists.'),
            [('Listas de convidados com aprovação', 'Guest lists with approval'), ('Acessos por zona e por hora', 'Access by zone and by time'),
             ('Protocolo recebe cada pessoa pelo nome', 'Protocol greets each person by name'), ('Relatórios para parceiros e patrocinadores', 'Reports for partners and sponsors')],
            'admin', ('Ver a gestão', 'See management')))))

    night = mock(('A noite agora', 'Tonight, now'), [
        (('Dentro do recinto', 'Inside the venue'), '1 284'), (('Fila no bar 2', 'Queue at bar 2'), '3 min'),
        (('Promoter n.º 1', 'Top promoter'), '212'), (('Mesa 12 · mínimo', 'Table 12 · minimum'), '80%'),
        (('Pedidos ao DJ', 'DJ requests'), '37'), (('Vaquinhas abertas', 'Open group kitties'), '19')],
        ('Lotação a 86%. Aviso enviado às portas.', 'Capacity at 86%. Alert sent to the gates.'), 'live dark-card')
    party = '<div class="split"><div>' + t('p', 'Bilhetes e pulseiras são só o princípio. O eKuEvents põe a festa no telemóvel de cada pessoa e a noite inteira no ecrã do organizador.', 'Tickets and wristbands are only the start. eKuEvents puts the party on everyone\'s phone and the whole night on the organiser\'s screen.', 'class="lead"') + t('h3', 'Para quem dança', 'For the crowd') + ticks(
        ('Pede a música ao DJ e paga o pedido com a carteira', 'Request a song from the DJ and pay for it from the wallet'),
        ('Dedicatórias e fotos no ecrã gigante, aprovadas antes de aparecer', 'Shout-outs and photos on the big screen, approved before they appear'),
        ('Vaquinha: o grupo junta saldo para a mesa ou a garrafa', 'Group kitty: friends pool balance for the table or the bottle'),
        ('Pacote de aniversário: entrada, bolo e garrafa reservados com o bilhete', 'Birthday pack: entry, cake and bottle booked with the ticket'),
        ('Happy hour relâmpago anunciado no telemóvel de quem está dentro', 'Flash happy hour announced on the phones of everyone inside'),
        ('Álbum da noite com a moldura do evento, pronto a partilhar', 'The night\'s album with the event frame, ready to share'),
        ('Regresso seguro: transporte parceiro pedido à saída', 'Safe ride home: partner transport booked at the exit')) + '</div>' + night + '</div><div class="split"><div>' + t('h3', 'Para quem organiza', 'For the organiser') + ticks(
        ('Liga dos promoters: ranking ao vivo, metas e prémios', 'Promoter league: live ranking, targets and prizes'),
        ('Mapa da noite: filas, bares e zonas com mais gente', 'Night map: queues, bars and the busiest zones'),
        ('Lotação ao momento e alerta antes de encher', 'Live capacity and an alert before it fills up'),
        ('Lineup, horários e mudanças avisados a todos de uma vez', 'Lineup, set times and changes sent to everyone at once')) + '</div><div>' + t('h3', 'Para quem volta', 'For the regulars') + ticks(
        ('Clientes fiéis reconhecidos: entrada rápida e ofertas', 'Loyal customers recognised: fast entry and perks'),
        ('Pontos por cada noite, trocados por bebidas ou bilhetes', 'Points for every night, swapped for drinks or tickets'),
        ('Pré-venda para quem veio à última edição', 'Presale for people who came to the last edition'),
        ('Campanhas para a próxima festa a partir de quem veio a esta', 'Campaigns for the next party built from who came to this one')) + '</div></div>'
    b += section('dark', 'festas', ('Festas e noites', 'Parties and nights'), ('O público também faz a festa', 'The crowd makes the party too'), party)

    invite = mock(('Convite', 'Invitation'), [
        (('Ana & Tomás', 'Ana & Tomás'), '♥'), (('Sábado, 13 de Fevereiro', 'Saturday, 13 February'), '16h00'),
        (('Presença', 'Attending'), '2'), (('A sua mesa', 'Your table'), '7')],
        ('Confirmar · Ver o mapa · Oferecer presente', 'Confirm · See the map · Give a gift'), 'live invite')
    wedding = '<div class="split"><div>' + t('p', 'Casamentos, lobolos, noivados, aniversários e baptizados. Os convidados recebem tudo no telemóvel, e os anfitriões sabem quem vem, onde se senta e o que já chegou.', 'Weddings, lobolos, engagements, birthdays and christenings. Guests get everything on their phone, and the hosts know who is coming, where they sit and what has arrived.', 'class="lead"') + t('h3', 'Para os anfitriões', 'For the hosts') + ticks(
        ('Lembretes automáticos a quem ainda não respondeu', 'Automatic reminders to anyone who has not replied'),
        ('Presenças em tempo real no dia, mesa a mesa', 'Live attendance on the day, table by table'),
        ('Orçamento, fornecedores e pagamentos com prazos', 'Budget, suppliers and payments with due dates'),
        ('Bar aberto ou com carteira, com o mesmo sistema das festas', 'Open bar or wallet bar, with the same system as parties'),
        ('Relatório final: quem veio, o que se ofereceu e o que se gastou', 'Final report: who came, what was given and what was spent')) + '</div>' + invite + '</div>' + boxes(
        (('Convite digital', 'Digital invitation'), ('Com os nomes, as fotos e as cores da festa, enviado por WhatsApp, SMS ou e-mail.', 'With the names, photos and colours of the day, sent by WhatsApp, SMS or e-mail.')),
        (('Confirmação num toque', 'One-tap RSVP'), ('Sim, não ou talvez, com acompanhantes, crianças e restrições alimentares. Os mais velhos confirmam por SMS ou USSD.', 'Yes, no or maybe, with plus-ones, children and dietary needs. Older guests reply by SMS or USSD.')),
        (('Mesas sem dor de cabeça', 'Seating without headaches'), ('Plano de mesas feito a arrastar nomes. À chegada, cada convidado vê a sua mesa no telemóvel.', 'A seating plan built by dragging names. On arrival, each guest sees their table on their phone.')),
        (('Só entra quem foi convidado', 'Only invited guests get in'), ('O convite tem código QR. O protocolo recebe cada convidado pelo nome e sabe quem falta.', 'The invitation carries a QR code. Protocol greets each guest by name and knows who is missing.')),
        (('Presentes e envelope digital', 'Gifts and digital envelope'), ('Lista de presentes e ofertas em dinheiro por M-Pesa, e-Mola ou cartão, cada uma com a sua mensagem.', 'A gift list and cash gifts by M-Pesa, e-Mola or card, each with its own message.')),
        (('O dia e o depois', 'The day and after'), ('Programa, mapa, transporte e alojamento para quem vem de fora. Depois, o álbum feito pelos convidados e um obrigado a cada um.', 'Schedule, map, transport and lodging for guests from out of town. Afterwards, an album made by the guests and a thank-you to each one.')))
    b += section('white', 'casamentos', ('Casamentos e eventos privados', 'Weddings and private events'), ('Do convite ao obrigado', 'From the invitation to the thank-you'), wedding)
    cams = ''.join(t('span', *c, 'class="on"' if i == 0 else '') for i, c in enumerate([('Palco', 'Stage'), ('Pista', 'Dance floor'), ('Bar VIP', 'VIP bar')]))
    chat = ''.join(f'<li><b>{n}</b>{t("span", *m)}</li>' for n, m in [('Lúcia, Lisboa', ('Que som! 🔥', 'What a sound! 🔥')), ('Edson, Joanesburgo', ('Saudades de Maputo', 'Missing Maputo')), ('Rita', ('Melhor noite do ano!', 'Best night of the year!'))])
    player = ('<figure><div class="stream"><div class="video"><span class="live">' + t('b', 'Ao vivo', 'Live') + '</span>' + t('span', '2 431 a assistir', '2,431 watching', 'class="viewers"')
              + '<div class="play">▶</div><div class="title">' + t('b', 'Noite Âmbar · Palco principal', 'Noite Âmbar · Main stage') + f'<div class="cams">{cams}</div></div><i class="prog"></i></div>'
              + '<div class="side"><div class="access">' + t('small', 'O seu acesso', 'Your access') + t('b', 'Bilhete virtual · 150 MT', 'Virtual ticket · 150 MT') + t('span', 'Pago com M-Pesa · válido num aparelho', 'Paid with M-Pesa · valid on one device') + '</div>'
              + f'<ul class="chat">{chat}</ul></div></div>' + t('figcaption', 'Exemplo ilustrativo', 'Illustrative example') + '</figure>')
    stream = t('p', 'Leve o evento a quem não pode estar: grátis para a família que está longe, ou com acesso pago que se vende como um bilhete.', 'Take the event to people who cannot be there: free for family far away, or paid access sold just like a ticket.', 'class="lead"') + player + '<div class="split"><div>' + t('h3', 'Para quem assiste', 'For viewers') + ticks(
        ('Assiste no telemóvel, no computador ou na televisão, sem instalar nada', 'Watch on a phone, computer or TV, with nothing to install'),
        ('Acesso pago com M-Pesa, e-Mola, cartão ou USSD, como um bilhete', 'Paid access by M-Pesa, e-Mola, card or USSD, just like a ticket'),
        ('Bilhete virtual com código: um acesso por pessoa, sem partilha do link', 'Virtual ticket with a code: one access per person, no link sharing'),
        ('Várias câmaras: palco, pista, campo ou altar', 'Several cameras: stage, dance floor, pitch or altar'),
        ('Chat e reacções ao vivo, moderados pelo organizador', 'Live chat and reactions, moderated by the organiser'),
        ('Qualidade que se ajusta à rede, para quem tem poucos dados', 'Quality that adapts to the network, for people with little data'),
        ('Repetição e melhores momentos depois do evento', 'Replay and highlights after the event'),
        ('Se a transmissão falhar, o reembolso é por escalões, pelo mesmo meio de pagamento', 'If the stream fails, refunds are tiered and go back through the original payment method')) + '</div><div>' + t('h3', 'Para quem organiza', 'For the organiser') + ticks(
        ('Grátis, pago ou só por convite, evento a evento', 'Free, paid or invitation only, event by event'),
        ('Pacotes: bilhete presencial com a transmissão incluída', 'Bundles: an in-person ticket with the stream included'),
        ('Casamentos e lobolos: a família no estrangeiro assiste em privado', 'Weddings and lobolos: family abroad watch in private'),
        ('Desporto: marcador e resultados por cima da imagem', 'Sport: score and results over the picture'),
        ('Patrocinador no ecrã e anúncios nos intervalos', 'Sponsor on screen and adverts in the breaks'),
        ('Quantos assistem, de onde e quanto rendeu, ao momento', 'How many are watching, from where and what it earned, as it happens')) + '</div></div>'
    b += section('dark', 'transmissao', ('Transmissão ao vivo', 'Live streaming'), ('Quem não vem também assiste', 'Those who cannot come still watch'), stream)

    tiles = ''.join(f'<div class="tile t{i}">{t("span", *l)}<b>{n}</b></div>' for i, (l, n) in enumerate([
        (('Cerimónia', 'Ceremony'), '124'), (('Pista', 'Dance floor'), '312'), (('Palco', 'Stage'), '208'), (('Pódio', 'Podium'), '48'), (('Convidados', 'Guests'), '536'), (('Bastidores', 'Backstage'), '71')]))
    album = ('<figure><div class="album"><div class="found">' + t('b', 'Está em 17 fotografias', 'You are in 17 photos') + t('span', 'Procurar com uma selfie', 'Search with a selfie', 'class="btn"') + f'</div><div class="tiles">{tiles}</div></div>'
             + t('figcaption', 'Exemplo ilustrativo', 'Illustrative example') + '</figure>')
    gallery = '<div class="split"><div>' + t('p', 'Fotógrafos oficiais e convidados enviam as fotografias para a mesma galeria, com a marca do evento, e cada pessoa encontra as suas.', 'Official photographers and guests send their photos to one gallery, with the event brand, and everyone finds their own.', 'class="lead"') + ticks(
        ('Fotógrafos carregam do terreno, convidados enviam pelo QR da mesa ou do bilhete', 'Photographers upload from the field, guests send through the QR on the table or ticket'),
        ('Encontre-se nas fotografias com uma selfie, só para quem aceita', 'Find yourself in the photos with a selfie, only for people who opt in'),
        ('Álbuns por momento: cerimónia, festa, palco, pódio, por dia', 'Albums by moment: ceremony, party, stage, podium, by day'),
        ('Moldura e marca de água do evento ou do patrocinador', 'Frame and watermark of the event or the sponsor'),
        ('Cada fotografia dos convidados é aprovada pelo organizador antes de aparecer', 'Every guest photo is approved by the organiser before it appears'),
        ('Galeria pública, só para quem esteve ou só para convidados', 'Gallery public, attendees only or guests only'),
        ('Download grátis, ou venda de fotografias em alta resolução e impressões', 'Free download, or sale of high-resolution photos and prints'),
        ('Partilha num toque e as melhores no ecrã gigante durante o evento', 'One-tap sharing, and the best ones on the big screen during the event')) + '</div>' + album + '</div>'
    b += section('white', 'galeria', ('Galeria do evento', 'Event gallery'), ('Todas as fotografias num só sítio', 'Every photo in one place'), gallery)
    b += section('', 'produto', ('Porquê eKuEvents', 'Why eKuEvents'), ('Menos filas, menos papel, menos dúvidas', 'Fewer queues, less paper, fewer doubts'), boxes(
        (('Ninguém passa duas vezes', 'No one gets in twice'), ('Cada crachá é verificado na hora. O ecrã diz autorizado ou recusado, e porquê.', 'Every badge is checked on the spot. The screen says authorised or refused, and why.')),
        (('Números no momento', 'Numbers as it happens'), ('A organização vê quantas pessoas foram servidas, onde e quando, sem esperar pelo fim do dia.', 'Organisers see how many people were served, where and when, without waiting for the end of the day.')),
        (('Excepções com responsável', 'Accountable exceptions'), ('Um supervisor autoriza com PIN e fica registado quem, quando e porquê.', 'A supervisor authorises with a PIN, and who, when and why are recorded.')),
        (('Resultados de confiança', 'Results people trust'), ('Quem introduz não é quem aprova. As correcções ficam registadas.', 'The person who enters is not the person who approves. Corrections are recorded.')),
        (('Público informado', 'An informed public'), ('Calendário, resultados e medalhas no telemóvel de qualquer pessoa, sem registo.', 'Schedule, results and medals on anyone\'s phone, with no sign-up.')),
        (('Relatórios prontos', 'Reports ready'), ('Exportação para Excel e PDF para a organização, parceiros e patrocinadores.', 'Excel and PDF exports for organisers, partners and sponsors.'))))
    tickets = '<div class="split"><div>' + t('h3', 'Vender', 'Sell') + ticks(
        ('Venda online com M-Pesa, e-Mola, Thembani Digital ou cartão', 'Online sales with M-Pesa, e-Mola, Thembani Digital or card'),
        ('Venda por USSD, em lojas e agentes parceiros e à porta', 'Sales by USSD, at partner shops and agents, and at the door'),
        ('Preço antecipado, lotes e lotação por tipo de bilhete', 'Early-bird prices, release phases and capacity per ticket type'),
        ('Lugares marcados, bilhetes de grupo, passes de vários dias e de época', 'Assigned seats, group tickets, multi-day and season passes'),
        ('Pacotes com bebidas ou artigos comprados com o bilhete', 'Drink and merchandise packs bought with the ticket'),
        ('Códigos de desconto, limite por comprador e lista de espera', 'Discount codes, a limit per buyer and a waiting list'),
        ('Cada promoter com o seu link, as suas vendas e a sua lista de convidados', 'Each promoter with their own link, sales and guest list'),
        ('Agenda pública com todos os eventos, pesquisa e calendário', 'A public listing of every event, with search and calendar')) + '</div><div>' + t('h3', 'Entrar', 'Enter') + ticks(
        ('Bilhete com código QR, no telemóvel, no WhatsApp ou por SMS', 'Ticket with a QR code, on the phone, in WhatsApp or by SMS'),
        ('Bilhete nominal, transferível e revendido ao preço de face', 'Named ticket, transferable and resold at face value'),
        ('Convites e cortesias só com autorização', 'Invitations and complimentary tickets only with approval'),
        ('Cada bilhete vale uma vez, com portões e zonas por tipo de bilhete', 'Each ticket is valid once, with gates and zones per ticket type'),
        ('Entradas e saídas contadas: sabe quantas pessoas estão no recinto', 'Entries and exits counted: you know how many people are inside'),
        ('Verificação de idade à entrada', 'Age check at the gate'),
        ('Portão a funcionar mesmo sem Internet', 'The gate keeps working without Internet')) + '</div></div>'
    b += section('white', 'bilhetes', ('Bilhetes e entradas', 'Tickets and entry'), ('Venda antes de abrir as portas', 'Sell before the doors open'), tickets)
    wallet = ('<div class="post"><header><img src="img/mark.svg" alt="">' + t('strong', 'O seu evento', 'Your event') + '</header><div class="card">'
              + t('span', 'Bilhete VIP · Carteira', 'VIP ticket · Wallet') + '<strong>450,00 MT</strong>' + t('span', 'Mostre este código no bar', 'Show this code at the bar') + '</div>'
              + t('p', 'Sem pulseira. Sem aplicação.', 'No wristband. No app.') + '</div>')
    phone = '<div class="split"><div>' + t('p', 'Quem tem smartphone entra, paga e carrega com ele. A pulseira fica para quem a prefere.', 'People with a smartphone get in, pay and top up with it. The wristband stays for those who prefer it.', 'class="lead"') + ticks(
        ('Bilhete e carteira na mesma página, sem instalar nada', 'Ticket and wallet on the same page, with nothing to install'),
        ('Paga no bar mostrando o código no ecrã ou com um toque NFC', 'Pay at the bar by showing the code on screen or with an NFC tap'),
        ('Pede pelo telemóvel e levanta no balcão, sem fila', 'Order on the phone and collect at the counter, with no queue'),
        ('Carrega a qualquer hora, e o saldo está sempre à vista', 'Top up at any time, with the balance always in view'),
        ('Aviso de cada pagamento e recibo no telemóvel', 'A notice for every payment and a receipt on the phone'),
        ('Passa saldo a um amigo e define o seu limite de gasto', 'Send balance to a friend and set your own spending limit'),
        ('Telemóvel perdido? O saldo fica na conta, não no aparelho', 'Lost phone? The balance stays in the account, not on the device'),
        ('Menos pulseiras para comprar, menos custo para o organizador', 'Fewer wristbands to buy, lower cost for the organiser')) + '</div><figure>' + wallet + t('figcaption', 'Exemplo ilustrativo', 'Illustrative example') + '</figure></div>'
    b += section('', 'telemovel', ('Telemóvel', 'Phone'), ('O telemóvel é a pulseira', 'The phone is the wristband'), phone)
    pay = t('p', 'Cada pessoa tem uma carteira. Paga com o telemóvel, a pulseira ou um cartão, e o dinheiro fica num só balcão.', 'Everyone has a wallet. They pay with a phone, a wristband or a card, and the cash stays at one desk.', 'class="lead"') + boxes(
        (('1. Carregue', '1. Top up'), ('No telemóvel, por USSD, nos quiosques self-service ou em dinheiro no balcão.', 'On the phone, by USSD, at self-service kiosks or in cash at the desk.')),
        (('2. Pague', '2. Pay'), ('Telemóvel, pulseira ou cartão no quiosque. Pagamento na hora, sem trocos.', 'Phone, wristband or card at the kiosk. Instant payment, no change needed.')),
        (('3. Receba o resto', '3. Get the rest back'), ('O saldo que sobra volta por carteira móvel ou no balcão, segundo regras definidas antes do evento.', 'Unspent balance comes back by mobile wallet or at the desk, under rules set before the event.'))) + ticks(
        ('Quiosques de bebidas, comida e loja, cada um com o seu preçário', 'Kiosks for drinks, food and merchandise, each with its own price list'),
        ('Stock por bar, que desce a cada venda, com alerta quando está a acabar', 'Stock per bar that drops with every sale, with an alert when it runs low'),
        ('Vendedores externos com a comissão e o valor a pagar calculados', 'Outside vendors with commission and amount due worked out'),
        ('Carregamento automático quando o saldo baixa', 'Automatic top-up when the balance runs low'),
        ('Pulseira ou cartão perdido bloqueado pelo próprio cliente, sem perder o saldo', 'A lost wristband or card is blocked by the customer, with no balance lost'),
        ('Ofertas, anulações e devoluções só com autorização de um administrador', 'Free drinks, voids and refunds only with an administrator\'s approval'),
        ('Rede local no recinto: vendas e carregamentos em dinheiro continuam sem Internet', 'Local network at the venue: sales and cash top-ups continue without Internet'),
        ('Recibos impressos ou no telemóvel e vendas exportadas para Excel', 'Receipts printed or on the phone, and sales exported to Excel'))
    b += section('dark', 'pagamentos', ('Pagamentos', 'Payments'), ('Sem dinheiro no bar', 'No cash at the bar'), pay)
    ussd = t('p', 'Por USSD, qualquer telemóvel compra, carrega e consulta, sem Internet e sem smartphone.', 'By USSD, any phone can buy, top up and check, with no Internet and no smartphone.', 'class="lead"') + boxes(
        (('Bilhetes', 'Tickets'), ('Marque o código do evento, escolha o bilhete e pague. O código chega por SMS e serve à entrada.', 'Dial the event code, choose the ticket and pay. The code arrives by SMS and works at the gate.')),
        (('Carteira', 'Wallet'), ('Carregue, consulte o saldo, bloqueie uma pulseira perdida e peça o que sobrou.', 'Top up, check the balance, block a lost wristband and ask for what is left.')),
        (('Promoters e agentes', 'Promoters and agents'), ('Vendem bilhetes e carregam carteiras pelo USSD, em qualquer bairro.', 'They sell tickets and top up wallets by USSD, in any neighbourhood.')),
        (('Informação', 'Information'), ('Horários, resultados e avisos do evento por SMS, para quem segue sem dados.', 'Schedule, results and event notices by SMS, for people following without data.')))
    b += section('white', 'ussd', ('USSD', 'USSD'), ('Também sem smartphone', 'No smartphone needed'), ussd)
    b += section('', 'contas', ('Mesas VIP e contas', 'VIP tables and accounts'), ('A noite fecha com as contas certas', 'The night closes with the right numbers'), boxes(
        (('Mesas VIP', 'VIP tables'), ('Planta das mesas, reserva online com sinal pago na hora e consumo comparado com o mínimo combinado.', 'Table floor plan, online booking with a deposit paid on the spot, and spend compared with the agreed minimum.')),
        (('Painel do organizador', 'Organiser\'s panel'), ('Bilhetes, entradas, vendas, saldos, despesas e resultado num só ecrã, ao momento.', 'Tickets, entries, sales, balances, expenses and result on one screen, as they happen.')),
        (('Caixa por funcionário', 'Cash per staff member'), ('Cada venda tem autor. Sabe quanto cada pessoa tem de entregar.', 'Every sale has an author. You know how much each person must hand over.')),
        (('Fecho da noite', 'End of night'), ('Carteiras conferidas, vendedores, ofertas e resultado, prontos antes de sair.', 'Wallets checked, vendors, free drinks and result, ready before you leave.')),
        (('Despesas e patrocinadores', 'Expenses and sponsors'), ('Orçamento, fornecedores, patrocínios, ponto de equilíbrio e lucro por evento.', 'Budget, suppliers, sponsorship, break-even and profit per event.')),
        (('Clientes e campanhas', 'Customers and campaigns'), ('Quem comprou e quando, com campanhas por WhatsApp, SMS e e-mail para o próximo evento.', 'Who bought and when, with WhatsApp, SMS and e-mail campaigns for the next event.'))))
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
        ('Pesquisa e subscrição de notícias por e-mail', 'Search and news subscription by e-mail'), ('Compra de bilhetes no próprio site do evento', 'Ticket sales on the event\'s own website')) + '</div><img class="frame" style="max-width:320px;margin:0 auto" src="img/web-mobile.jpg" width="500" height="1000" loading="lazy" alt="O site no telemóvel"></div>'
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
            + t('h3', 'Jogos da Juventude da Região 5 da AUSC', 'AUSC Region 5 Youth Games') + t('p', 'Maputo, Dezembro de 2026. Crachás, refeições e serviços, 15 modalidades, 684 medalhas validadas, site em duas línguas e redes sociais automáticas.', 'Maputo, December 2026. Badges, meals and services, 15 sports, 684 validated medals, a two-language website and automatic social media.')
            + t('a', 'Ler o caso', 'Read the case', 'class="button" href="casos/maputo-2026/"') + '</div></div>')
    b += section('white', 'clientes', ('Clientes', 'Clients'), ('Quem usa o eKuEvents', 'Who uses eKuEvents'), case)
    faq = ''.join(f'<details>{t("summary", *q)}{t("p", *a)}</details>' for q, a in [
        (('Serve para eventos que não são desportivos?', 'Does it work for non-sport events?'), ('Sim. Festas e festivais usam bilhetes, pulseiras e bares. Conferências usam crachás e serviços. Os resultados e medalhas entram quando há competição.', 'Yes. Parties and festivals use tickets, wristbands and bars. Conferences use badges and services. Results and medals come in when there is competition.')),
        (('Serve para casamentos e festas privadas?', 'Does it work for weddings and private parties?'), ('Sim. Convites, confirmações, mesas, entrada por QR, presentes e álbum, com ou sem bar pago.', 'Yes. Invitations, RSVPs, seating, QR entry, gifts and an album, with or without a paid bar.')),
        (('Os convidados têm de instalar alguma coisa?', 'Do guests have to install anything?'), ('Não. Tudo abre no navegador do telemóvel, e quem não tem smartphone usa SMS ou USSD.', 'No. Everything opens in the phone browser, and people without a smartphone use SMS or USSD.')),
        (('A transmissão pode ser paga?', 'Can the stream be paid?'), ('Sim. O acesso vende-se como um bilhete, por M-Pesa, e-Mola, cartão ou USSD, ou fica grátis ou só por convite. Se a transmissão falhar, o reembolso é por escalões, pelo mesmo meio de pagamento.', 'Yes. Access is sold like a ticket, by M-Pesa, e-Mola, card or USSD, or it can be free or invitation only. If the stream fails, refunds are tiered and go back through the original payment method.')),
        (('Quem pode ver as fotografias?', 'Who can see the photos?'), ('O organizador decide: públicas, só para quem esteve no evento ou só para convidados. As fotografias enviadas pelos convidados só aparecem depois de aprovadas.', 'The organiser decides: public, attendees only or guests only. Photos sent by guests only appear once approved.')),
        (('Precisa de Internet?', 'Does it need Internet?'), ('O recinto tem a sua própria rede local, por isso o portão, as pulseiras e os carregamentos em dinheiro continuam sem Internet. Os pagamentos móveis dependem da rede do operador.', 'The venue has its own local network, so the gate, wristbands and cash top-ups keep working without Internet. Mobile payments depend on the operator\'s network.')),
        (('Quem recebe o dinheiro?', 'Who receives the money?'), ('O organizador, nas suas contas de comerciante M-Pesa, e-Mola ou Thembani Digital. A eKutiva não guarda o dinheiro dos bilhetes nem das carteiras.', 'The organiser, in their own M-Pesa, e-Mola or Thembani Digital merchant accounts. eKutiva does not hold ticket or wallet money.')),
        (('Preciso de pulseiras?', 'Do I need wristbands?'), ('Não. O telemóvel faz o mesmo. As pulseiras e os cartões ficam para quem não quer usar o telemóvel.', 'No. The phone does the same. Wristbands and cards are there for people who would rather not use their phone.')),
        (('Funciona em telemóveis simples?', 'Does it work on basic phones?'), ('Sim. Por USSD compra-se o bilhete, carrega-se a carteira e consulta-se o saldo, sem Internet.', 'Yes. By USSD people buy tickets, top up the wallet and check the balance, with no Internet.')),
        (('E o saldo que sobra?', 'What about unspent balance?'), ('Volta para a carteira móvel do cliente ou é devolvido no balcão. As regras ficam escritas antes do evento.', 'It goes back to the customer\'s mobile wallet or is returned at the desk. The rules are set in writing before the event.')),
        (('De quem são os dados?', 'Who owns the data?'), ('Do organizador, que os pode exportar no fim do evento.', 'The organiser, who can export it at the end of the event.')),
        (('Pode ter a identidade do nosso evento?', 'Can it carry our event identity?'), ('Sim. O site e os materiais são preparados com o nome, o logótipo e as cores do evento.', 'Yes. The website and materials are prepared with the event name, logo and colours.'))])
    b += section('', 'perguntas', ('Perguntas', 'Questions'), ('Perguntas frequentes', 'Frequently asked questions'), faq)
    b += cta('Vamos preparar o seu evento', 'Let us prepare your event')
    page('index.html', 'eKuEvents · Gestão de eventos: festas, casamentos, bilhetes, pagamentos e resultados', 'Bilhetes, convites, pagamentos com telemóvel, pulseira ou USSD, acessos, resultados ao vivo, site público e redes sociais automáticas para festas, casamentos, desporto e conferências.', b)

# ---------- case: Maputo 2026 ----------
def bars(rows, unit=''):
    top = max(v for _, v in rows)
    return '<div class="chart">' + ''.join(f'<div class="bar">{t("span", *l)}<i style="--w:{round(v * 100 / top)}%"></i><span>{v}{unit}</span></div>' for l, v in rows) + '</div>'

def maputo():
    base = '../../'
    hero = (t('span', 'Caso · Desporto', 'Case · Sport', 'class="eyebrow"') + t('h1', 'Jogos da Juventude em Maputo', 'Youth Games in Maputo')
            + t('p', 'Jogos da Juventude da Região 5 da AUSC, 3 a 13 de Dezembro de 2026. Onze delegações da África Austral, quinze modalidades e treze locais, com crachás, serviços, resultados e medalhas no mesmo sistema.', 'AUSC Region 5 Youth Games, 3 to 13 December 2026. Eleven Southern African delegations, fifteen sports and thirteen venues, with badges, services, results and medals in one system.', 'class="lead"')
            + t('a', 'Visitar o site do evento', 'Visit the event website', 'class="button" href="https://auscregion5maputo2026.co.mz"')
            + t('a', 'Pedir uma demonstração', 'Request a demonstration', f'class="button ghost" href="{CONTACT}"'))
    b = f'<section><div class="wrap split"><div>{hero}</div>' + f'<img class="frame" src="{base}img/web-medals.jpg" width="1100" height="773" alt="Quadro de medalhas dos Jogos">' + '</div></section>\n'
    b += section('dark', 'numeros', ('Em números', 'In numbers'), ('Os Jogos, contados pelo sistema', 'The Games, counted by the system'), stats(
        ('11', ('dias', 'days')), ('11', ('delegações', 'delegations')), ('15', ('modalidades', 'sports')), ('13', ('locais', 'venues')),
        ('176', ('resultados oficiais com medalhas', 'official medal results')), ('684', ('medalhas atribuídas', 'medals awarded'))))
    days = [(('4 dez', '4 Dec'), 6), (('5 dez', '5 Dec'), 6), (('6 dez', '6 Dec'), 67), (('7 dez', '7 Dec'), 62), (('8 dez', '8 Dec'), 78),
            (('9 dez', '9 Dec'), 153), (('10 dez', '10 Dec'), 188), (('11 dez', '11 Dec'), 109), (('12 dez', '12 Dec'), 12), (('13 dez', '13 Dec'), 3)]
    table = [(('África do Sul', 'South Africa'), 176), (('Zimbabué', 'Zimbabwe'), 139), (('Namíbia', 'Namibia'), 83), (('Moçambique', 'Mozambique'), 78), (('Zâmbia', 'Zambia'), 59),
             (('Angola', 'Angola'), 58), (('Botsuana', 'Botswana'), 33), (('Malawi', 'Malawi'), 32), (('Eswatíni', 'Eswatini'), 18), (('Lesoto', 'Lesotho'), 8)]
    pace = ('<div class="split"><div>' + t('h3', 'Medalhas por dia', 'Medals per day') + t('p', 'No dia mais intenso, 10 de Dezembro, saíram 188 medalhas. Cada uma foi validada antes de aparecer no quadro.', 'On the busiest day, 10 December, 188 medals were awarded. Each one was validated before it reached the table.') + bars(days)
            + '</div><div>' + t('h3', 'Medalhas por delegação', 'Medals by delegation') + t('p', '224 ouros, 224 pratas e 236 bronzes. Moçambique, o anfitrião, ficou em quarto lugar, com 25 ouros.', '224 gold, 224 silver and 236 bronze. Mozambique, the host, finished fourth with 25 gold.') + bars(table) + '</div></div>')
    b += section('white', 'medalhas', ('Medalhas', 'Medals'), ('684 medalhas, nenhuma sem validação', '684 medals, none without validation'), pace)
    did = boxes(
        (('Acreditação e crachás', 'Accreditation and badges'), ('Lista do Comité importada de Excel, crachás emitidos, anulados e reemitidos, com o historial de cada pessoa.', 'The Committee list imported from Excel, badges issued, revoked and reissued, with each person\'s history.')),
        (('Serviços no terreno', 'Services in the field'), ('Refeições, gelo para as equipas médicas e lavandaria, lidos por crachá em terminais portáteis. Uma refeição por pessoa e por serviço.', 'Meals, ice for medical teams and laundry, scanned by badge on handhelds. One meal per person per service.')),
        (('Excepções com PIN', 'Exceptions with a PIN'), ('Cada recusa mostra o motivo. Só um supervisor autoriza uma excepção, e fica registado quem, quando e porquê.', 'Every refusal shows the reason. Only a supervisor can authorise an exception, and who, when and why are recorded.')),
        (('Resultados com dupla validação', 'Results checked twice'), ('Um operador introduz, outro responsável aprova com PIN. Correcções e anulações ficam com versão e auditoria.', 'One operator enters, another officer approves with a PIN. Corrections and withdrawals are versioned and audited.')),
        (('Quadro e classificações sozinhos', 'Tables that build themselves'), ('Medalhas, classificações por grupo e corrida das medalhas calculadas só a partir de resultados publicados.', 'Medals, group standings and the medal race calculated only from published results.')),
        (('Público informado', 'An informed public'), ('Site em português e inglês, actualizado ao vivo, com cartões para partilhar cada resultado e o quadro de medalhas.', 'A website in Portuguese and English, updated live, with shareable cards for each result and the medal table.')))
    b += section('', 'feito', ('O que fizemos', 'What we did'), ('Do refeitório ao pódio', 'From the dining hall to the podium'), did)
    gallery = '<div class="split">' + fig(base, 'web-home', ('Página inicial com o resumo de cada dia', 'Home page with each day\'s summary')) + fig(base, 'autorizado', ('Terminal portátil a autorizar uma refeição', 'Handheld authorising a meal'), 462, 1000) + '</div>'
    b += section('white', 'imagens', ('Imagens', 'Pictures'), ('O sistema durante os Jogos', 'The system during the Games'), gallery)
    proof = boxes(
        (('Os crachás passam a bilhetes', 'Badges become tickets'), ('A mesma leitura que controlou refeições valida entradas, zonas VIP e convites.', 'The same scan that controlled meals validates entry, VIP zones and invitations.')),
        (('Os terminais passam a bares', 'Handhelds become bars'), ('Os mesmos terminais com impressora vendem, recebem pagamentos e imprimem recibos.', 'The same handhelds with printers sell, take payments and print receipts.')),
        (('A validação passa às contas', 'Validation moves to the accounts'), ('A regra de quem introduz não ser quem aprova serve as ofertas, as anulações e o fecho da noite.', 'The rule that the person entering is not the person approving covers free drinks, voids and closing the night.')))
    b += section('dark', 'para-si', ('Para o seu evento', 'For your event'), ('Provado no desporto, pronto para a sua festa', 'Proven in sport, ready for your party'), proof)
    b += cta('Quer o mesmo no seu evento?', 'Want the same at your event?')
    page('casos/maputo-2026/index.html', 'Jogos da Juventude em Maputo · Caso eKuEvents', 'Como o eKuEvents apoiou os Jogos da Juventude da Região 5 da AUSC em Maputo: 11 delegações, 15 modalidades, 13 locais e 684 medalhas validadas.', b)

home()
maputo()
