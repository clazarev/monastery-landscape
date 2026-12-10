"""Generate three standalone catalogue pages. Run python3 build.py after editing records."""
import json
from html import escape
from pathlib import Path

languages = ('ru','en','el')
files = ('index.html','en.html','el.html')
def records(name):
    return json.loads(Path(name + '.json').read_text())
for i, lang in enumerate(languages):
    def t(*strings):
        return strings[i]
    def field(row,key):
        value=row[key]
        return escape(value[lang] if isinstance(value,dict) else value)
    title=t('Пейзаж с монастырём','Landscape with a Monastery','Τοπίο με μοναστήρι')
    brand=t('Архив одной картины','A painting in the archives','Το αρχείο ενός πίνακα')
    sections=dict(zip(['object','photos','museum','history','auctions','sources'],t(
        ['Карточка картины','Фотографии','Сравнения','Выставки','Аукционы','Источники'],
        ['Object record','Photographs','Comparisons','Exhibitions','Auctions','Sources'],
        ['Ταυτότητα','Φωτογραφίες','Συγκρίσεις','Εκθέσεις','Δημοπρασίες','Πηγές'])))
    def heading(key):
        return f'<section id="{key}"><h2>{sections[key]}</h2>'
    def entries(name):
        parts=[]
        for r in records(name):
            extras=''
            for key, label in [('illustration',t('Иллюстрация','Illustration','Εικόνα')),('result',t('Ведомость результатов','Results sheet','Πίνακας αποτελεσμάτων'))]:
                if r.get(key):
                    extras+=f' · <a href="{field(r,key)}">{label} ↗</a>'
            parts.append(f'<article class="entry"><h3>{field(r,"title")}</h3><p>{field(r,lang)}</p><a href="{field(r,"url")}">{t("Открыть источник","View source","Δείτε την πηγή")} ↗</a>{extras}</article>')
        return '<div class="entries">'+''.join(parts)+'</div>'
    links=''.join(f'<a href="#{key}">{val}</a>' for key,val in sections.items())
    switch=''.join(f'<a lang="{l}" hreflang="{l}" href="{f}" '+('aria-current="page"' if l==lang else '')+f'>{l.upper()}</a>' for l,f in zip(languages,files))
    photo=t('Н. Химона. «Мистра», 1926. Работа для сравнения.','N. Cheimonas. Mystras, 1926. Comparative work.','Ν. Χειμώνας. Μυστράς, 1926. Συγκριτικό έργο.')
    credit='https://commons.wikimedia.org/wiki/File:Nikolaos_Himonas_-_Mystras_(1920s).jpg'
    intro=t('Греческая надпись, дата, читаемая как 1927, и номер на обороте. Исследование возможного авторства Николая Петровича Химоны.','A Greek inscription, a date read as 1927 and a number on the reverse. An inquiry into the proposed attribution to Nikolaos Cheimonas.','Μια ελληνική επιγραφή, μια χρονολογία που διαβάζεται ως 1927 και ένας αριθμός στην πίσω όψη. Έρευνα για την πιθανή απόδοση στον Νικόλαο Χειμώνα.')
    front=t('Исследуемая картина. Фотография, предоставленная для досье.','The painting under study. Photograph supplied for this dossier.','Ο υπό μελέτη πίνακας. Φωτογραφία που παραχωρήθηκε για τον φάκελο.')
    text=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · {brand}</title><meta name="description" content="{intro}"><link rel="stylesheet" href="style.css"><script defer src="view.js"></script></head><body><a class="skip" href="#object">{sections["object"]}</a><header><div class="wrap mast"><span><span class="mark" aria-hidden="true">❦</span>{brand}</span><div class="langs">{switch}</div></div></header><main class="wrap"><div class="hero"><div><small>{t("Исследовательское досье","Attribution dossier","Φάκελος τεκμηρίωσης")}</small><h1>{title}</h1><p class="lead">{intro}</p></div><figure><button data-photo="assets/front.jpg"><img src="assets/front.jpg" alt="{front}"></button><figcaption>{front}</figcaption></figure></div><nav>{links}</nav>'''
    text+=heading('object')+'<div class="facts">'
    cards=[
        (t('Подтверждено источниками','Documented','Τεκμηριωμένα στοιχεία'),t('В карточках Химоны есть архитектурный пейзаж «Мистра» и датированный 1927 годом «Делос». Обе работы приведены в разделе сравнений.','The records for Cheimonas include the architectural landscape Mystras and a Delos dated 1927. Both have entries below.','Στο έργο του Χειμώνα καταγράφονται ο Μυστράς και η Δήλος του 1927. Και τα δύο τεκμηριώνονται παρακάτω.')),
        (t('Рабочая гипотеза','Working hypothesis','Υπόθεση εργασίας'),t('Предыдущий исследователь прочёл подпись как «Ν. Χειμώνα», а название на обороте как «Τοπίο με Μοναστήρι». Эти чтения послужили отправной точкой поиска.','The earlier inquiry read the signature as “Ν. Χειμώνα” and the title on the reverse as “Τοπίο με Μοναστήρι”. These readings guided the search.','Στην προηγούμενη έρευνα προτάθηκαν οι αναγνώσεις «Ν. Χειμώνα» για την υπογραφή και «Τοπίο με Μοναστήρι» για τον τίτλο στην πίσω όψη.')),
        (t('Открытые вопросы','Unverified details','Εκκρεμή ζητήματα'),t('Размеры, материал основы, история владения и место на картине неизвестны. На обороте читается «92». Кто поставил номер и что он обозначал, неизвестно.','Dimensions, support, ownership history and the location depicted remain unknown. The reverse bears the mark “92”. Its origin and meaning are unknown.','Παραμένουν άγνωστα οι διαστάσεις, το υπόστρωμα, η προέλευση και ο εικονιζόμενος τόπος. Στην πίσω όψη διαβάζεται «92». Παραμένει άγνωστο ποιος έγραψε τον αριθμό και τι δήλωνε.'))]
    for label,para in cards:
        text+=f'<article><small>{label}</small><p>{para}</p></article>'
    text+='</div></section>'+heading('photos')
    photos=records('photos')
    if photos:
        text+='<div class="gallery">'
        for p in photos:
            caption=field(p,lang)
            text+=f'<figure><button class="photo" data-photo="{field(p,"src")}"><img src="{field(p,"src")}" alt="{caption}"></button><figcaption>{caption}</figcaption></figure>'
        text+='</div>'
    else:
        text+='<p class="note">'+t('В опубликованной переписке отмечены четыре загруженных изображения. Сами снимки пока недоступны. Для сравнения нужны общий вид, оборот целиком и крупные планы подписи и номера при боковом свете.','The shared conversation records four image uploads. The photographs themselves are currently unavailable. A full front and reverse, together with close-ups of the signature and number in raking light, would allow comparison.','Στην κοινοποιημένη συζήτηση αναφέρονται τέσσερις εικόνες. Οι ίδιες οι φωτογραφίες δεν είναι διαθέσιμες. Για τη σύγκριση χρειάζονται η κύρια και η πίσω όψη, καθώς και λεπτομέρειες της υπογραφής και του αριθμού με πλάγιο φωτισμό.')+'</p>'
    text+='</section>'
    for section,deck in [
        ('museum',t('Для локализации важны взаимное положение построек, силуэт колокольни и линия рельефа. По названию установить монастырь нельзя.','Identifying the site requires the relative positions of buildings, the silhouette of the bell tower and the surrounding landforms. The title alone leaves the site open.','Για την ταύτιση χρειάζεται σύγκριση της διάταξης των κτισμάτων, του περιγράμματος του καμπαναριού και του αναγλύφου. Ο τίτλος μόνος του δεν αρκεί.')),
        ('history',t('Чтобы связать картину с выставкой, нужны запись № 92 и независимый признак совпадения — например, размеры, имя владельца или фотография.','Connecting this painting to an exhibition requires entry 92 and an independent match, such as dimensions, an owner’s name or a photograph.','Για να συνδεθεί ο πίνακας με έκθεση χρειάζεται η εγγραφή 92 και ένα ανεξάρτητο στοιχείο ταύτισης, όπως οι διαστάσεις, το όνομα κατόχου ή φωτογραφία.')),
        ('auctions',t('Результаты относятся к конкретным лотам. Валюта и сведения о комиссиях сохранены по источнику. Оценка исследуемой картины остаётся открытой. Иллюстрации доступны в карточках лотов.','Each result concerns the named lot. Currencies and fee information follow the source. The painting under study has yet to be valued. The lot records link to illustrations.','Κάθε αποτέλεσμα αφορά τον συγκεκριμένο λαχνό. Το νόμισμα και οι προμήθειες ακολουθούν την πηγή. Η αποτίμηση του υπό έρευνα έργου παραμένει ανοιχτή. Οι εικόνες είναι διαθέσιμες στις καρτέλες των λαχνών.'))]:
        text+=heading(section)+f'<p class="deck">{deck}</p>' 
        if section=='museum':
            details=t('Фрагмент подписи «Мистры», внизу слева','Detail of the Mystras signature at lower left','Λεπτομέρεια της υπογραφής στον Μυστρά, κάτω αριστερά')
            text+=f'<div class="gallery"><figure><button class="photo" data-photo="assets/mystras.jpg"><img src="assets/mystras.jpg" alt="{photo}"></button><figcaption>{photo} <a href="{credit}">Wikimedia Commons ↗</a></figcaption></figure><figure><button class="photo" data-photo="assets/mystras-signature.jpg"><img src="assets/mystras-signature.jpg" alt="{details}"></button><figcaption>{details}</figcaption></figure></div>'
        text+=entries(section)+'</section>'
    text+=heading('sources')+'<h3>'+t('История проверки','Research history','Ιστορικό της έρευνας')+'</h3><p class="deck">'+t('10 декабря 2026 года. Из открытой переписки извлечены варианты надписей и ссылки на лоты. Сведения сопоставлены с музейными записями, прессой и результатами торгов. Проверены пять страниц PDF и четыре фотографии. В подписи последняя цифра даты сохранилась фрагментарно. Отдельный исходный HTML не поступил.','10 December 2026. Readings and lot references were recovered from the shared conversation and checked against museum records, press references and auction results. All five PDF pages and four photographs were reviewed. The last digit of the painted date is fragmentary. The separate original HTML file was unavailable.','10 Δεκεμβρίου 2026. Οι αναγνώσεις των επιγραφών και οι παραπομπές στους λαχνούς αντλήθηκαν από την κοινοποιημένη συζήτηση και ελέγχθηκαν με βάση μουσειακές καταγραφές, τον Τύπο και αποτελέσματα δημοπρασιών. Εξετάστηκαν οι πέντε σελίδες του PDF και οι τέσσερις φωτογραφίες. Το τελευταίο ψηφίο της χρονολογίας σώζεται αποσπασματικά. Το αρχικό αρχείο HTML δεν ήταν διαθέσιμο.')+'</p>'
    text+='<p class="deck">'+t('Варианты имени для поиска','Names used in searches','Παραλλαγές ονόματος στην αναζήτηση')+' — Николай Петрович Химона · Νικόλαος Χειμώνας · Nikolaos Cheimonas · Nikolaos Chimonas · Nikolai Khimona · Nicolaus Chimona.</p>'+entries('sources')+'</section></main>'
    text+=f'''<footer class="wrap"><a href="https://github.com/clazarev/monastery-landscape">{t("Материалы и история изменений","Research files and revision history","Αρχεία και ιστορικό αλλαγών")} ↗</a></footer><dialog aria-labelledby="caption"><div class="tools"><button id="zoom" aria-pressed="false">{t("Масштаб 1:1","Actual size","Φυσικό μέγεθος")}</button><button data-close>{t("Закрыть","Close","Κλείσιμο")} ×</button></div><p id="caption"></p><div class="viewer"><img alt=""></div></dialog></body></html>'''
    Path(files[i]).write_text(text)
