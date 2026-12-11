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
            illustration = ''
            if figure := r.get('figure'):
                src = field(figure, 'src')
                caption = field(figure, 'caption')
                illustration = f'<figure class="entry-photo"><button class="photo" data-photo="{src}"><img src="{src}" alt="{caption}" loading="lazy"></button><figcaption>{caption}</figcaption></figure>'
            parts.append(f'<article class="entry"><h3>{field(r,"title")}</h3>{illustration}<p>{field(r,lang)}</p><a href="{field(r,"url")}">{t("Открыть источник","View source","Δείτε την πηγή")} ↗</a>{extras}</article>')
        return '<div class="entries">'+''.join(parts)+'</div>'
    links=''.join(f'<a href="#{key}">{val}</a>' for key,val in sections.items())
    switch=''.join(f'<a lang="{l}" hreflang="{l}" href="{f}" '+('aria-current="page"' if l==lang else '')+f'>{l.upper()}</a>' for l,f in zip(languages,files))
    photo=t('Н. Химона. «Мистра», 1926. Работа для сравнения.','N. Cheimonas. Mystras, 1926. Comparative work.','Ν. Χειμώνας. Μυστράς, 1926. Συγκριτικό έργο.')
    credit='https://commons.wikimedia.org/wiki/File:Nikolaos_Himonas_-_Mystras_(1920s).jpg'
    intro=t('Справа внизу можно прочесть «Ν. Χειμώνα» и, менее уверенно, «1927». Эти надписи позволяют предположить, что картину написал Николай Петрович Химона. Подтверждения в каталогах пока нет.','The signature appears to give the name of Nikolaos Cheimonas. The date beside it may read 1927. No catalogue entry found so far securely identifies this painting.','Η υπογραφή φαίνεται να γράφει το όνομα του Νικολάου Χειμώνα. Δίπλα της διακρίνεται μια χρονολογία, πιθανώς 1927. Μέχρι στιγμής δεν έχει βρεθεί καταχώριση που να ταυτίζει με ασφάλεια τον πίνακα.')
    front=t('Картина в раме. Подпись видна справа внизу.','The painting in its frame. The signature is at the lower right.','Ο πίνακας με την κορνίζα του. Η υπογραφή διακρίνεται κάτω δεξιά.')
    text=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · {brand}</title><meta name="description" content="{intro}"><link rel="stylesheet" href="style.css"><script defer src="view.js"></script></head><body><a class="skip" href="#object">{sections["object"]}</a><header><div class="wrap mast"><span><span class="mark" aria-hidden="true">❦</span>{brand}</span><div class="langs">{switch}</div></div></header><main class="wrap"><div class="hero"><div><small>{t("Исследовательское досье","Attribution dossier","Φάκελος τεκμηρίωσης")}</small><h1>{title}</h1><p class="lead">{intro}</p></div><figure><button data-photo="assets/front.jpg"><img src="assets/front.jpg" alt="{front}"></button><figcaption>{front}</figcaption></figure></div><nav>{links}</nav>'''
    text+=heading('object')+'<div class="facts">'
    cards=[
        (t('Подтверждено источниками','Documented','Τεκμηριωμένα στοιχεία'),t('На обороте виден номер «92». Для сравнения сохранились две работы Химоны близких лет — «Мистра» 1926 года в каталоге Vergos и «Делос» 1927 года в Национальной галерее Греции.','The reverse bears the number 92. Vergos records Mystras (1926), and the National Gallery of Greece holds Delos (1927). Both are close to the proposed date.','Στην πίσω όψη διακρίνεται ο αριθμός 92. Ο Μυστράς του 1926 καταγράφεται στον κατάλογο του οίκου Vergos και η Δήλος του 1927 ανήκει στην Εθνική Πινακοθήκη. Και τα δύο έργα είναι κοντά στην προτεινόμενη χρονολογία.')),
        (t('Рабочая гипотеза','Working hypothesis','Υπόθεση εργασίας'),t('В первом отчёте предложено чтение «Ν. Χειμώνα». Надпись на обороте прочитана как «Τοπίο με Μοναστήρι», по-русски — «Пейзаж с монастырём». Отсюда и рабочее название.','The first report reads the signature as “Ν. Χειμώνα”. Its reading of the inscription on the back, “Τοπίο με Μοναστήρι”, gives the painting its working title, Landscape with a Monastery.','Στην πρώτη έκθεση προτείνεται η ανάγνωση «Ν. Χειμώνα» για την υπογραφή. Από την επιγραφή στην πίσω όψη, που διαβάστηκε ως «Τοπίο με Μοναστήρι», προέρχεται ο προσωρινός τίτλος.')),
        (t('Открытые вопросы','Unverified details','Εκκρεμή ζητήματα'),t('Кто поставил номер и что он обозначал? Для проверки нужны сведения о прежних владельцах. Размеры картины, материал основы и место, которое изобразил художник, тоже предстоит установить.','Who wrote the number, and what did it refer to? The painting’s ownership history could help answer that question. Its dimensions, support and the place depicted also remain unknown.','Ποιος σημείωσε τον αριθμό και σε τι αναφερόταν; Στοιχεία για τους προηγούμενους κατόχους θα βοηθούσαν στην έρευνα. Παραμένουν επίσης άγνωστα οι διαστάσεις, το υλικό του υποστρώματος και ο τόπος που απεικονίζεται.'))]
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
        ('museum',t('Светлая колокольня стоит слева от высокой башни, а дома тянутся вдоль низкого берега. По этим деталям можно проверить предполагаемый вид. Для сравнения подписи ниже приведён увеличенный фрагмент «Мистры».','A pale belfry stands to the left of a tall tower. The houses follow a low shore. These details help test proposed locations. The detail from Mystras below allows a closer look at the signature.','Ένα ανοιχτόχρωμο καμπαναριό στέκει αριστερά από έναν ψηλό πύργο. Τα σπίτια ακολουθούν τη χαμηλή όχθη. Αυτές οι λεπτομέρειες βοηθούν στον έλεγχο των πιθανών τοποθεσιών. Για την υπογραφή, παρατίθεται λεπτομέρεια από τον Μυστρά.')),
        ('history',t('Афинская газета описала посмертную выставку Химоны в ноябре 1929 года. Связать с ней номер на обороте помогла бы запись под № 92 с размерами картины, именем владельца или фотографией.','An Athens newspaper reviewed the memorial exhibition in November 1929. An entry for exhibit 92 giving dimensions, an owner’s name or a photograph could link the mark on the back to that show.','Αθηναϊκή εφημερίδα έγραψε για τη μεταθανάτια έκθεση του Χειμώνα τον Νοέμβριο του 1929. Μια εγγραφή για το έκθεμα 92 με διαστάσεις, όνομα κατόχου ή φωτογραφία θα βοηθούσε να συνδεθεί ο αριθμός στην πίσω όψη με την έκθεση.')),
        ('auctions',t('Для каждого лота приведены известные суммы в валюте торгов. Там, где аукционный дом раскрывает комиссию, указано, входит ли она в итог. Стоимость самого «Пейзажа с монастырём» пока не оценивали.','Prices are given in the original currency. Where the auction house specifies fees, the entry says whether the result includes them. The painting in this dossier has yet to be valued.','Οι τιμές αναφέρονται στο νόμισμα της δημοπρασίας. Όπου ο οίκος δίνει στοιχεία για την προμήθεια, διευκρινίζεται αν περιλαμβάνεται στο τελικό ποσό. Η αξία του υπό μελέτη πίνακα παραμένει ανοιχτή.'))]:
        text+=heading(section)+f'<p class="deck">{deck}</p>' 
        if section=='museum':
            details=t('Фрагмент подписи «Мистры», внизу слева','Detail of the Mystras signature at lower left','Λεπτομέρεια της υπογραφής στον Μυστρά, κάτω αριστερά')
            text+=f'<div class="gallery"><figure><button class="photo" data-photo="assets/mystras.jpg"><img src="assets/mystras.jpg" alt="{photo}"></button><figcaption>{photo} <a href="{credit}">Wikimedia Commons ↗</a></figcaption></figure><figure><button class="photo" data-photo="assets/mystras-signature.jpg"><img src="assets/mystras-signature.jpg" alt="{details}"></button><figcaption>{details}</figcaption></figure></div>'
        text+=entries(section)+'</section>'
    text+=heading('sources')+'<h3>'+t('История проверки','Research history','Ιστορικό της έρευνας')+'</h3><p class="deck">'+t('10 декабря 2026 года. Основой досье стали четыре фотографии, пятистраничный PDF и переписка о картине. Ссылки из отчёта сверили с каталогами и прессой тех лет. На крупном снимке подписи последняя цифра даты видна лишь частично. Исходная HTML-версия отчёта была недоступна.','10 December 2026. This dossier draws on four photographs, a five-page report and the correspondence about the painting. References in the report were checked against catalogues and period newspapers and journals. Only part of the last digit of the date is visible in the close-up. The original HTML report was unavailable.','10 Δεκεμβρίου 2026. Ο φάκελος βασίστηκε σε τέσσερις φωτογραφίες, μια πεντασέλιδη έκθεση σε PDF και τη σχετική αλληλογραφία. Οι παραπομπές ελέγχθηκαν σε καταλόγους και στον Τύπο της εποχής. Στη λεπτομέρεια της υπογραφής διακρίνεται μόνο μέρος του τελευταίου ψηφίου της χρονολογίας. Η αρχική έκθεση σε μορφή HTML δεν ήταν διαθέσιμη.')+'</p>'
    text+='<p class="deck">'+t('Варианты имени для поиска','Names used in searches','Παραλλαγές ονόματος στην αναζήτηση')+' — Николай Петрович Химона · Νικόλαος Χειμώνας · Nikolaos Cheimonas · Nikolaos Chimonas · Nikolai Khimona · Nicolaus Chimona.</p>'+entries('sources')+'</section></main>'
    text+=f'''<footer class="wrap"><a href="https://github.com/clazarev/monastery-landscape">{t("Материалы и история изменений","Research files and revision history","Αρχεία και ιστορικό αλλαγών")} ↗</a></footer><dialog aria-labelledby="caption"><div class="tools"><button id="zoom" aria-pressed="false">{t("Масштаб 1:1","Actual size","Φυσικό μέγεθος")}</button><button data-close>{t("Закрыть","Close","Κλείσιμο")} ×</button></div><p id="caption"></p><div class="viewer"><img alt=""></div></dialog></body></html>'''
    Path(files[i]).write_text(text)
