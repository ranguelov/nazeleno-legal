"""Builds index.html, privacy.html and terms.html for «на зелено» (EN / BG / RU).

The texts live here, in one place. Run: python3 build.py
Each page holds all three languages; ?lang=en|bg|ru (or the browser language) picks one.
"""
import html
import json
import re

EMAIL = "ranguelovstanislav@gmail.com"
BASE = "https://ranguelov.github.io/nazeleno-legal"
LANGS = ["en", "bg", "ru"]
LANG_NAME = {"en": "English", "bg": "Български", "ru": "Русский"}

UI = {
    "en": {"updated": "Effective date", "date": "24 December 2026", "home": "All documents",
           "privacy": "Privacy Policy", "terms": "Terms of Use",
           "tag": "Bulgarian driving theory, category B"},
    "bg": {"updated": "В сила от", "date": "24 декември 2026 г.", "home": "Всички документи",
           "privacy": "Политика за поверителност", "terms": "Условия за ползване",
           "tag": "Теория за шофьорска книжка, категория B"},
    "ru": {"updated": "Действует с", "date": "24 декабря 2026 г.", "home": "Все документы",
           "privacy": "Политика конфиденциальности", "terms": "Условия использования",
           "tag": "Теория на права в Болгарии, категория B"},
}

PRIVACY = {
    "en": [
        ("In short", "«на зелено» (\"the App\") has **no account, no ads and no analytics or tracking**. "
         "We do not collect personal data, and nothing you do in the App is sent to us or to anyone else. "
         "This applies to the Android and the iOS versions."),
        ("Data on your device", "To work, the App keeps on your device: your study progress (answers, mistakes, "
         "questions to repeat), your study plan (exam date, daily goal), your settings (interface and question "
         "language, reminders) and whether Full access is unlocked. This data stays on your device and is never "
         "sent to us. It is deleted when you delete the App or clear its data. Your own device backup "
         "(Android backup or iCloud) may include it; that backup is under your control and the terms of Google or Apple."),
        ("Purchases", "Full access is a one-time purchase made through **Google Play** (Android) or the **App Store** (iOS). "
         "Payment is processed by Google or Apple under their own privacy policies. We do not receive your name, "
         "e-mail or payment card details. The App only receives the store's confirmation that Full access was "
         "bought, so it can unlock it and restore it."),
        ("Reminders", "If you turn reminders on, the App schedules **local notifications** on your device. "
         "They do not use a server or push tokens. You can turn them off in the App or in your device settings."),
        ("Ratings", "The App may show the store's standard rating prompt (Google Play In-App Review or the App Store). "
         "It is handled by Google or Apple; we receive no personal data from it."),
        ("Internet", "The App works offline. A connection is used only by Google Play or the App Store to make or "
         "restore a purchase, and by your browser when you open a link, such as this page."),
        ("Children", "The App does not collect personal data from anyone, including children."),
        ("Your rights", "Because we hold no personal data about you, there is nothing for us to access, correct or "
         "delete: the data on your device is under your control. If you have a question, write to us. You also "
         "have the right to complain to the Bulgarian Commission for Personal Data Protection (cpdp.bg) or to the "
         "data protection authority of your country."),
        ("Changes", "If this policy changes, we will publish the new version on this page with a new date."),
        ("Contact", f"Developer of «на зелено»: {EMAIL}"),
    ],
    "bg": [
        ("Накратко", "«на зелено» („Приложението“) **няма профил, реклами, анализи или проследяване**. "
         "Не събираме лични данни и нищо от това, което правите в Приложението, не се изпраща до нас или до други. "
         "Това важи за версиите за Android и iOS."),
        ("Данни на устройството", "За да работи, Приложението пази на устройството ви: напредъка (отговори, грешки, "
         "въпроси за преговор), учебния план (дата на изпита, дневна цел), настройките (език на интерфейса и на "
         "въпросите, напомняния) и дали е отключен Пълният достъп. Тези данни остават на устройството ви и никога "
         "не се изпращат до нас. Изтриват се, когато изтриете Приложението или данните му. Собственото ви резервно "
         "копие (Android backup или iCloud) може да ги включва; то е под ваш контрол и по условията на Google или Apple."),
        ("Покупки", "Пълният достъп е еднократна покупка чрез **Google Play** (Android) или **App Store** (iOS). "
         "Плащането се обработва от Google или Apple по техните политики за поверителност. Ние не получаваме "
         "името, имейла или данните на платежната ви карта. Приложението получава само потвърждение от магазина, "
         "че Пълният достъп е закупен, за да го отключи и възстанови."),
        ("Напомняния", "Ако включите напомнянията, Приложението насрочва **локални известия** на устройството ви. "
         "Те не използват сървър или push токени. Можете да ги изключите в Приложението или в настройките на устройството."),
        ("Оценки", "Приложението може да покаже стандартния прозорец за оценка на магазина (Google Play In-App Review "
         "или App Store). Той се обработва от Google или Apple; ние не получаваме лични данни от него."),
        ("Интернет", "Приложението работи без интернет. Връзка се използва само от Google Play или App Store за "
         "покупка или възстановяване и от браузъра ви, когато отворите линк, например тази страница."),
        ("Деца", "Приложението не събира лични данни от никого, включително от деца."),
        ("Вашите права", "Тъй като не съхраняваме лични данни за вас, няма какво да предоставим, коригираме или "
         "изтрием: данните на устройството ви са под ваш контрол. Ако имате въпрос, пишете ни. Имате право и на "
         "жалба до Комисията за защита на личните данни (cpdp.bg) или до органа по защита на данните във вашата държава."),
        ("Промени", "Ако политиката се промени, ще публикуваме новата версия на тази страница с нова дата."),
        ("Контакт", f"Разработчик на «на зелено»: {EMAIL}"),
    ],
    "ru": [
        ("Коротко", "В «на зелено» («Приложение») **нет аккаунта, рекламы, аналитики и отслеживания**. "
         "Мы не собираем личные данные, и ничего из того, что вы делаете в Приложении, не отправляется нам или кому-то ещё. "
         "Это касается версий для Android и iOS."),
        ("Данные на устройстве", "Для работы Приложение хранит на вашем устройстве: прогресс (ответы, ошибки, "
         "вопросы на повтор), учебный план (дата экзамена, цель на день), настройки (язык интерфейса и вопросов, "
         "напоминания) и признак открытого Полного доступа. Эти данные остаются на устройстве и никогда не "
         "отправляются нам. Они удаляются вместе с Приложением или его данными. Ваша собственная резервная копия "
         "(Android backup или iCloud) может их включать; она под вашим контролем и по правилам Google или Apple."),
        ("Покупки", "Полный доступ — разовая покупка через **Google Play** (Android) или **App Store** (iOS). "
         "Оплату проводят Google или Apple по своим политикам конфиденциальности. Мы не получаем ваше имя, "
         "email или данные банковской карты. Приложение получает от магазина только подтверждение покупки, "
         "чтобы открыть и восстановить Полный доступ."),
        ("Напоминания", "Если вы включите напоминания, Приложение ставит **локальные уведомления** на устройстве. "
         "Они не используют сервер или push-токены. Отключить можно в Приложении или в настройках устройства."),
        ("Оценки", "Приложение может показать стандартное окно оценки магазина (Google Play In-App Review или App Store). "
         "Его обрабатывают Google или Apple; личных данных мы из него не получаем."),
        ("Интернет", "Приложение работает без интернета. Подключение нужно только Google Play или App Store для "
         "покупки и восстановления, а также вашему браузеру, когда вы открываете ссылку, например эту страницу."),
        ("Дети", "Приложение не собирает личные данные ни у кого, в том числе у детей."),
        ("Ваши права", "Мы не храним ваших личных данных, поэтому нам нечего предоставить, исправить или удалить: "
         "данные на устройстве под вашим контролем. Если есть вопрос, напишите нам. Вы также вправе подать жалобу "
         "в Комиссию по защите персональных данных Болгарии (cpdp.bg) или в надзорный орган своей страны."),
        ("Изменения", "Если политика изменится, мы опубликуем новую версию на этой странице с новой датой."),
        ("Контакт", f"Разработчик «на зелено»: {EMAIL}"),
    ],
}

TERMS = {
    "en": [
        ("Who we are", f"«на зелено» (\"the App\") is provided by its developer (\"we\"). Contact: {EMAIL}."),
        ("What the App is", "The App helps you prepare for the theory part of the Bulgarian category B driving exam. "
         "It is an **unofficial** study aid. It is not affiliated with, endorsed by or connected to the Executive "
         "Agency \"Automobile Administration\" (IAAA) or any other public authority. Questions follow the official "
         "category B exam set; videos are taken from the official IAAA exam set. English and Russian translations are "
         "unofficial. We do not guarantee that you will pass the exam, or that the question set matches the exam on "
         "the day you take it."),
        ("Licence", "We grant you a personal, non-exclusive, non-transferable licence to install and use the App on "
         "devices you own or control, for your own non-commercial study. You may not copy, resell, redistribute, "
         "decompile or modify the App or its content, except where the law allows this."),
        ("Free and paid features", "Most of the App is free. Some features (explanations to answers and unlimited "
         "mock exams; the free version includes 2 mock exams) are unlocked by a **one-time purchase** (\"Full access\") "
         "made through **Google Play** (Android) or the **App Store** (iOS). It is not a subscription and is not renewed "
         "or charged again. The price is shown in the App and in the store before you pay."),
        ("Payment, restore and refunds", "Payment is processed by Google or Apple under their terms; we do not receive "
         "or store your payment details. Full access is linked to the Google account or Apple ID used for the purchase "
         "and can be restored on another device of the same platform with the same account (\"Restore\" in the App). "
         "Refunds are handled by Google or Apple under their refund policies and your statutory rights as a consumer, "
         "which these terms do not limit."),
        ("No account, no personal data", "The App has no account or sign-in. It does not collect, sell or send "
         "personal data. Your progress, settings and study plan are stored only on your device; if you delete the App "
         "or its data, they may be lost. Your own device backup may include this data. "
         f"See our Privacy Policy: {BASE}/privacy.html"),
        ("Reminders", "If you turn them on, the App shows local notifications on your device. They are created on the "
         "device and do not use a server. You can turn them off in the App or in your device settings."),
        ("Offline use and availability", "The App works without an internet connection. Google Play or the App Store "
         "needs a connection to make or restore a purchase. We may update, change or stop supporting the App. We try to "
         "keep the content accurate, but traffic rules and the official question set may change."),
        ("Liability", "The App is provided \"as is\". To the extent the law allows, we are not liable for indirect or "
         "consequential loss, or for the result of your exam. Nothing in these terms excludes liability that cannot be "
         "excluded by law, including your rights as a consumer under EU and Bulgarian law."),
        ("App Store", "If you got the App from the App Store, Apple's Licensed Application End User License Agreement "
         "also applies. Apple is not responsible for the App or its content and has no obligation to provide support for it."),
        ("Changes", f"We may update these terms. The current version is always available at {BASE}/terms.html, with its "
         "date. If a change materially affects you, we will tell you in the App."),
        ("Law", "These terms are governed by the law of Bulgaria. This does not take away the protection of the "
         "mandatory consumer law of the country where you live."),
    ],
    "bg": [
        ("Кои сме ние", f"Приложението «на зелено» („Приложението“) се предоставя от неговия разработчик („ние“). Контакт: {EMAIL}."),
        ("Какво е Приложението", "Приложението помага за подготовка за теоретичния изпит за шофьорска книжка категория B "
         "в България. То е **неофициално** учебно помагало. Не е свързано с Изпълнителна агенция „Автомобилна "
         "администрация“ (ИААА) или друг държавен орган и не е одобрено от тях. Въпросите следват официалния изпитен "
         "набор за категория B; видеоклиповете са от официалния изпитен набор на ИААА. Преводите на английски и руски са "
         "неофициални. Не гарантираме, че ще издържите изпита или че наборът от въпроси ще съвпада с изпита в деня, "
         "в който се явявате."),
        ("Лиценз", "Предоставяме ви личен, неизключителен и непрехвърлим лиценз да инсталирате и използвате Приложението "
         "на свои устройства за собствена некомерсиална подготовка. Не можете да копирате, препродавате, разпространявате, "
         "декомпилирате или променяте Приложението и съдържанието му, освен когато законът го позволява."),
        ("Безплатни и платени функции", "По-голямата част от Приложението е безплатна. Някои функции (обяснения към "
         "отговорите и неограничени пробни изпити; безплатно — 2 пробни изпита) се отключват с **еднократна покупка** "
         "(„Пълен достъп“) чрез **Google Play** (Android) или **App Store** (iOS). Това не е абонамент: не се подновява "
         "и не се таксува повторно. Цената се показва в Приложението и в магазина преди плащане."),
        ("Плащане, възстановяване, връщане на суми", "Плащането се обработва от Google или Apple по техните условия; ние "
         "не получаваме и не съхраняваме платежните ви данни. Пълният достъп е свързан с профила в Google или Apple ID, "
         "от който е направена покупката, и може да се възстанови на друго устройство със същата платформа и същия "
         "профил (бутон „Възстанови“). Връщането на суми е по правилата на Google или Apple и по правата ви на "
         "потребител, които тези условия не ограничават."),
        ("Без профил и лични данни", "Приложението няма профил и вход. То не събира, не продава и не изпраща лични "
         "данни. Прогресът, настройките и планът се пазят само на устройството ви; ако изтриете Приложението или данните "
         "му, те може да се загубят. Собственото ви резервно копие може да ги включва. "
         f"Политика за поверителност: {BASE}/privacy.html?lang=bg"),
        ("Напомняния", "Ако ги включите, Приложението показва локални известия на устройството. Те се създават на "
         "устройството, без сървър. Можете да ги изключите в Приложението или в настройките на устройството."),
        ("Работа без интернет и наличност", "Приложението работи без интернет. За покупка и възстановяване Google Play "
         "или App Store изисква връзка. Можем да обновяваме, променяме Приложението или да спрем поддръжката му. "
         "Стараем се съдържанието да е точно, но правилата и официалният набор от въпроси може да се променят."),
        ("Отговорност", "Приложението се предоставя „както е“. Доколкото законът позволява, не носим отговорност за "
         "косвени вреди и за резултата от изпита ви. Нищо в тези условия не изключва отговорност, която не може да бъде "
         "изключена по закон, включително правата ви на потребител по правото на ЕС и на България."),
        ("App Store", "Ако сте изтеглили Приложението от App Store, важи и Лицензионното споразумение с крайния "
         "потребител на Apple (Licensed Application EULA). Apple не отговаря за Приложението и съдържанието му и няма "
         "задължение да предоставя поддръжка за него."),
        ("Промени", f"Можем да актуализираме тези условия. Актуалната версия с дата е винаги достъпна на "
         f"{BASE}/terms.html?lang=bg. За съществени промени ще ви уведомим в Приложението."),
        ("Приложимо право", "Към условията се прилага правото на България. Това не ви лишава от защитата на "
         "задължителните потребителски норми на държавата, в която живеете."),
    ],
    "ru": [
        ("Кто мы", f"Приложение «на зелено» («Приложение») предоставляет его разработчик («мы»). Связь: {EMAIL}."),
        ("Что это за Приложение", "Приложение помогает подготовиться к теоретической части экзамена на права "
         "категории B в Болгарии. Это **неофициальное** учебное пособие. Оно не связано с Исполнительным агентством "
         "«Автомобильная администрация» (ИААА) или другими госорганами и не одобрено ими. Вопросы соответствуют "
         "официальному экзаменационному набору категории B; видео взяты из официального набора ИААА. Переводы на "
         "английский и русский неофициальные. Мы не гарантируем, что вы сдадите экзамен или что набор вопросов "
         "совпадёт с экзаменом в день сдачи."),
        ("Лицензия", "Мы даём вам личную, неисключительную, непередаваемую лицензию устанавливать и использовать "
         "Приложение на своих устройствах для собственной некоммерческой учёбы. Нельзя копировать, перепродавать, "
         "распространять, декомпилировать или изменять Приложение и его содержимое, кроме случаев, разрешённых законом."),
        ("Бесплатные и платные функции", "Большая часть Приложения бесплатна. Некоторые функции (объяснения к ответам "
         "и пробные экзамены без ограничений; бесплатно — 2 пробных экзамена) открываются **разовой покупкой** "
         "(«Полный доступ») через **Google Play** (Android) или **App Store** (iOS). Это не подписка: она не "
         "продлевается и повторно не списывается. Цена показана в Приложении и в магазине до оплаты."),
        ("Оплата, восстановление, возврат", "Оплату проводят Google или Apple по своим правилам; мы не получаем и не "
         "храним ваши платёжные данные. Полный доступ привязан к аккаунту Google или Apple ID, с которого сделана "
         "покупка, и восстанавливается на другом устройстве той же платформы с тем же аккаунтом (кнопка "
         "«Восстановить»). Возвраты — по правилам Google или Apple и вашим правам потребителя, которые эти условия "
         "не ограничивают."),
        ("Без аккаунта и личных данных", "В Приложении нет аккаунта и входа. Оно не собирает, не продаёт и не "
         "передаёт личные данные. Прогресс, настройки и план хранятся только на вашем устройстве; при удалении "
         "Приложения или его данных они могут потеряться. Ваша собственная резервная копия может их включать. "
         f"Политика конфиденциальности: {BASE}/privacy.html?lang=ru"),
        ("Напоминания", "Если вы их включите, Приложение показывает локальные уведомления на устройстве. Они создаются "
         "на устройстве, без сервера. Отключить можно в Приложении или в настройках устройства."),
        ("Работа без интернета и доступность", "Приложение работает без интернета. Для покупки и восстановления "
         "Google Play или App Store нужно подключение. Мы можем обновлять, менять Приложение или прекратить его "
         "поддержку. Мы стараемся, чтобы содержимое было точным, но правила и официальный набор вопросов могут меняться."),
        ("Ответственность", "Приложение предоставляется «как есть». В пределах, допустимых законом, мы не отвечаем за "
         "косвенные убытки и за результат вашего экзамена. Ничто в этих условиях не исключает ответственность, которую "
         "нельзя исключить по закону, включая ваши права потребителя по праву ЕС и Болгарии."),
        ("App Store", "Если вы установили Приложение из App Store, действует также лицензионное соглашение Apple с "
         "конечным пользователем (Licensed Application EULA). Apple не отвечает за Приложение и его содержимое и не "
         "обязана оказывать по нему поддержку."),
        ("Изменения", f"Мы можем обновлять эти условия. Актуальная версия с датой всегда доступна по адресу "
         f"{BASE}/terms.html?lang=ru. О существенных изменениях сообщим в Приложении."),
        ("Право", "К условиям применяется право Болгарии. Это не лишает вас защиты обязательных норм о правах "
         "потребителей страны, где вы живёте."),
    ],
}


def inline(text: str) -> str:
    t = html.escape(text, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(https://[^\s<]+[^\s<.,;:])", r'<a href="\1">\1</a>', t)
    t = t.replace(EMAIL, f'<a href="mailto:{EMAIL}">{EMAIL}</a>')
    t = re.sub(r"\b(cpdp\.bg)\b", r'<a href="https://www.cpdp.bg">\1</a>', t)
    return t


CSS = """
@font-face{font-family:Onest;src:url(fonts/Onest-Regular.ttf) format("truetype");font-weight:400;font-display:swap}
@font-face{font-family:Onest;src:url(fonts/Onest-Medium.ttf) format("truetype");font-weight:500;font-display:swap}
@font-face{font-family:Onest;src:url(fonts/Onest-SemiBold.ttf) format("truetype");font-weight:600;font-display:swap}
@font-face{font-family:Onest;src:url(fonts/Onest-Bold.ttf) format("truetype");font-weight:700;font-display:swap}
:root{--bg:#F1EFF8;--card:#FFFFFF;--ink:#24262C;--muted:#636771;--brand:#155A36;--deep:#0F3B2E;
--lime:#A8E936;--mint:#E0EDE3;--mint-stroke:#DDF5E5;--line:#E6E6ED}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 Onest,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.wrap{max-width:760px;margin:0 auto;padding:24px 16px 56px}
header{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-bottom:24px}
.logo{font-weight:700;font-size:22px;color:var(--deep);text-decoration:none;letter-spacing:-.01em}
.logo i{display:inline-block;width:.32em;height:.32em;border-radius:50%;background:var(--lime);margin-left:.08em}
.langs{display:flex;gap:4px;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:4px}
.langs a{font-weight:600;font-size:14px;color:var(--muted);text-decoration:none;padding:6px 14px;border-radius:999px;border:.5px solid transparent}
.langs a.on{background:var(--mint);border-color:var(--mint-stroke);color:var(--brand)}
.card{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:32px 28px}
h1{font-weight:700;font-size:32px;line-height:1.2;color:var(--deep);margin:0 0 8px;letter-spacing:-.015em}
.date{color:var(--muted);font-size:15px;margin:0 0 28px}
h2{font-weight:600;font-size:19px;color:var(--brand);margin:28px 0 6px}
h2 span{color:var(--muted);font-weight:500;margin-right:6px}
p{margin:0}
a{color:var(--brand);text-underline-offset:2px;word-break:break-word}
strong{font-weight:600;color:var(--deep)}
footer{margin-top:24px;color:var(--muted);font-size:14px;display:flex;gap:16px;flex-wrap:wrap}
footer a{color:var(--muted)}
.docs{display:grid;gap:12px;margin-top:8px}
.doc{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:18px 20px;border-radius:16px;background:var(--bg);text-decoration:none;color:var(--deep);font-weight:600;font-size:18px}
.doc:after{content:"→";color:var(--brand)}
.doc:hover{background:var(--mint)}
.js section[data-lang]{display:none}.js section[data-lang].on{display:block}
section[data-lang]+section[data-lang]{margin-top:24px}
.js section[data-lang]+section[data-lang]{margin-top:0}
@media (max-width:520px){.card{padding:24px 18px;border-radius:20px}h1{font-size:26px}}
"""

JS = """
(function(){var L=["en","bg","ru"],q=new URLSearchParams(location.search).get("lang"),h=location.hash.slice(1),
n=(navigator.language||"en").slice(0,2),l=L.indexOf(q)>=0?q:L.indexOf(h)>=0?h:L.indexOf(n)>=0?n:"en";
document.documentElement.classList.add("js");
function set(x){l=x;document.documentElement.lang=x;
document.querySelectorAll("section[data-lang]").forEach(function(s){s.classList.toggle("on",s.dataset.lang===x)});
document.querySelectorAll(".langs a").forEach(function(a){a.classList.toggle("on",a.dataset.lang===x)});
document.querySelectorAll("a[data-keep]").forEach(function(a){a.href=a.dataset.keep+"?lang="+x});
document.querySelectorAll("[data-k]").forEach(function(a){a.textContent=T[x][a.dataset.k]});
var t=document.querySelector("section.on [data-title]");if(t)document.title=t.dataset.title}
document.querySelectorAll(".langs a").forEach(function(a){a.addEventListener("click",function(e){e.preventDefault();
set(a.dataset.lang);history.replaceState(null,"","?lang="+a.dataset.lang)})});set(l)})();
"""


def page(name: str, title_en: str, body: str) -> str:
    langs = "".join(f'<a href="?lang={l}" data-lang="{l}" lang="{l}">{l.upper()}</a>' for l in LANGS)
    other = "terms" if name == "privacy" else "privacy"
    foot = (f'<a href="index.html" data-keep="index.html" data-k="home">{UI["en"]["home"]}</a>'
            if name != "index" else "")
    if name != "index":
        foot += f'<a href="{other}.html" data-keep="{other}.html" data-k="{other}">{UI["en"][other]}</a>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title_en)}</title>
<meta name="theme-color" content="#F1EFF8">
<link rel="preload" href="fonts/Onest-Regular.ttf" as="font" type="font/ttf" crossorigin>
<style>{CSS}</style>
<script>document.documentElement.classList.add("js")</script>
</head>
<body>
<div class="wrap">
<header><a class="logo" href="index.html" data-keep="index.html">на зелено<i></i></a><nav class="langs" aria-label="Language">{langs}</nav></header>
{body}
<footer>{foot}<span>{EMAIL and f'<a href="mailto:{EMAIL}">{EMAIL}</a>'}</span></footer>
</div>
<script>var T={json.dumps({l: {k: UI[l][k] for k in ("home", "privacy", "terms")} for l in LANGS}, ensure_ascii=False)};{JS}</script>
</body>
</html>
"""


def doc(name: str, data: dict) -> str:
    out = []
    for l in LANGS:
        u = UI[l]
        items = "\n".join(
            f'<h2><span>{i}.</span>{inline(h)}</h2>\n<p>{inline(t)}</p>' for i, (h, t) in enumerate(data[l], 1))
        title = f"{u[name]} — на зелено"
        out.append(f'<section data-lang="{l}" lang="{l}" class="card"><h1 data-title="{html.escape(title)}">{u[name]}</h1>'
                   f'<p class="date">{u["updated"]}: {u["date"]}</p>\n{items}</section>')
    return page(name, f"{UI['en'][name]} — на зелено", "\n".join(out))


def index() -> str:
    out = []
    for l in LANGS:
        u = UI[l]
        out.append(f'<section data-lang="{l}" lang="{l}" class="card"><h1 data-title="на зелено">на зелено</h1>'
                   f'<p class="date">{u["tag"]}</p><div class="docs">'
                   f'<a class="doc" href="privacy.html?lang={l}">{u["privacy"]}</a>'
                   f'<a class="doc" href="terms.html?lang={l}">{u["terms"]}</a></div></section>')
    return page("index", "на зелено — legal", "\n".join(out))


def markdown(name: str, data: dict) -> str:
    lines = [f"# {UI['en'][name]} — «на зелено» (Android + iOS)", "",
             f"Published: {BASE}/{name}.html (?lang=en|bg|ru). Source of truth: repo nazeleno-legal, build.py.", ""]
    for l in LANGS:
        lines += ["---", "", f"## {LANG_NAME[l]}", "", f"**{UI[l]['updated']}:** {UI[l]['date']}", ""]
        lines += [f"**{i}. {h}.** {t}\n" for i, (h, t) in enumerate(data[l], 1)]
    return "\n".join(lines)


if __name__ == "__main__":
    import sys
    open("privacy.html", "w").write(doc("privacy", PRIVACY))
    open("terms.html", "w").write(doc("terms", TERMS))
    open("index.html", "w").write(index())
    if len(sys.argv) > 1:  # optional: export Markdown copies, e.g. into the app repo's docs/legal
        for n, d in (("privacy", PRIVACY), ("terms", TERMS)):
            open(f"{sys.argv[1]}/{n}.md", "w").write(markdown(n, d))
    print("ok")
