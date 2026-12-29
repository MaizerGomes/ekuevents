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
        ('produto', 'Produto', 'Product'), ('bilhetes', 'Bilhetes', 'Tickets'), ('telemovel', 'Pagamentos', 'Payments'), ('admin', 'Gestão', 'Management'), ('social', 'Redes sociais', 'Social media'), ('clientes', 'Clientes', 'Clients')])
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
    hero = (t('span', 'Festas · Festivais · Desporto · Conferências', 'Parties · Festivals · Sport · Conferences', 'class="eyebrow"')
            + t('h1', 'O seu evento, sob controlo.', 'Your event, under control.')
            + t('p', 'Do primeiro bilhete ao fecho das contas: entradas, pagamentos com o telemóvel ou a pulseira, USSD para qualquer telemóvel, serviços no terreno, resultados ao vivo, um site público e publicações automáticas nas redes sociais.', 'From the first ticket to the final accounts: entry, payment by phone or wristband, USSD for any phone, services in the field, live results, a public website and automatic social media posts.', 'class="lead"')
            + t('a', 'Pedir uma demonstração', 'Request a demonstration', f'class="button" href="{CONTACT}"')
            + t('a', 'Ver um caso real', 'See a real case', 'class="button ghost" href="casos/maputo-2026/"'))
    b += f'<section><div class="wrap split"><div>{hero}</div><img class="frame" src="img/web-medals.jpg" width="1100" height="773" alt="Quadro de medalhas ao vivo"></div></section>\n'
    b += section('dark', 'numeros', ('Primeiro evento', 'First event'), ('Já usado num evento internacional', 'Already used at an international event'),
        stats(('11', ('delegações', 'delegations')), ('15', ('modalidades', 'sports')), ('15', ('locais', 'venues')), ('1 000+', ('provas no programa', 'events on the programme'))))
    b += section('white', 'eventos', ('Para quem', 'Who it is for'), ('Um sistema, cada tipo de evento', 'One system, every kind of event'), boxes(
        (('Festas e festivais', 'Parties and festivals'), ('Bilhetes, promoters, pagamentos com telemóvel ou pulseira, bares, mesas VIP e contas da noite.', 'Tickets, promoters, payment by phone or wristband, bars, VIP tables and the night\'s accounts.')),
        (('Desporto', 'Sport'), ('Lugares marcados, passes de época, acreditação, marcador ao vivo, classificações, quadros eliminatórios e medalhas.', 'Assigned seats, season passes, accreditation, live scores, standings, knockout brackets and medals.')),
        (('Conferências e feiras', 'Conferences and fairs'), ('Inscrições, crachás, expositores e stands, agenda, refeições e serviços.', 'Registration, badges, exhibitors and stands, agenda, meals and services.')),
        (('Institucionais e privados', 'Institutional and private'), ('Convidados, acessos por zona, serviços e relatórios para parceiros e patrocinadores.', 'Guests, access by zone, services and reports for partners and sponsors.'))))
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
            + t('h3', 'Jogos da Juventude da Região 5 da AUSC', 'AUSC Region 5 Youth Games') + t('p', 'Maputo, Dezembro de 2026. Refeições, serviços, 15 modalidades, site em duas línguas e redes sociais automáticas.', 'Maputo, December 2026. Meals, services, 15 sports, a two-language website and automatic social media.')
            + t('a', 'Ler o caso', 'Read the case', 'class="button" href="casos/maputo-2026/"') + '</div></div>')
    b += section('white', 'clientes', ('Clientes', 'Clients'), ('Quem usa o eKuEvents', 'Who uses eKuEvents'), case)
    faq = ''.join(f'<details>{t("summary", *q)}{t("p", *a)}</details>' for q, a in [
        (('Serve para eventos que não são desportivos?', 'Does it work for non-sport events?'), ('Sim. Festas e festivais usam bilhetes, pulseiras e bares. Conferências usam crachás e serviços. Os resultados e medalhas entram quando há competição.', 'Yes. Parties and festivals use tickets, wristbands and bars. Conferences use badges and services. Results and medals come in when there is competition.')),
        (('Precisa de Internet?', 'Does it need Internet?'), ('O recinto tem a sua própria rede local, por isso o portão, as pulseiras e os carregamentos em dinheiro continuam sem Internet. Os pagamentos móveis dependem da rede do operador.', 'The venue has its own local network, so the gate, wristbands and cash top-ups keep working without Internet. Mobile payments depend on the operator\'s network.')),
        (('Quem recebe o dinheiro?', 'Who receives the money?'), ('O organizador, nas suas contas de comerciante M-Pesa, e-Mola ou Thembani Digital. A eKutiva não guarda o dinheiro dos bilhetes nem das carteiras.', 'The organiser, in their own M-Pesa, e-Mola or Thembani Digital merchant accounts. eKutiva does not hold ticket or wallet money.')),
        (('Preciso de pulseiras?', 'Do I need wristbands?'), ('Não. O telemóvel faz o mesmo. As pulseiras e os cartões ficam para quem não quer usar o telemóvel.', 'No. The phone does the same. Wristbands and cards are there for people who would rather not use their phone.')),
        (('Funciona em telemóveis simples?', 'Does it work on basic phones?'), ('Sim. Por USSD compra-se o bilhete, carrega-se a carteira e consulta-se o saldo, sem Internet.', 'Yes. By USSD people buy tickets, top up the wallet and check the balance, with no Internet.')),
        (('E o saldo que sobra?', 'What about unspent balance?'), ('Volta para a carteira móvel do cliente ou é devolvido no balcão. As regras ficam escritas antes do evento.', 'It goes back to the customer\'s mobile wallet or is returned at the desk. The rules are set in writing before the event.')),
        (('De quem são os dados?', 'Who owns the data?'), ('Do organizador, que os pode exportar no fim do evento.', 'The organiser, who can export it at the end of the event.')),
        (('Pode ter a identidade do nosso evento?', 'Can it carry our event identity?'), ('Sim. O site e os materiais são preparados com o nome, o logótipo e as cores do evento.', 'Yes. The website and materials are prepared with the event name, logo and colours.'))])
    b += section('', 'perguntas', ('Perguntas', 'Questions'), ('Perguntas frequentes', 'Frequently asked questions'), faq)
    b += cta('Vamos preparar o seu evento', 'Let us prepare your event')
    page('index.html', 'eKuEvents · Gestão de eventos: bilhetes, pagamentos, acessos, resultados e redes sociais', 'Bilhetes, pagamentos com telemóvel, pulseira ou USSD, acessos, refeições, resultados ao vivo, site público e redes sociais automáticas para festas, desporto e conferências.', b)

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
