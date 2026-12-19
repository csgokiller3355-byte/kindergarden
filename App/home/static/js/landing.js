// ===== Landing Page JS =====

// ===== TRANSLATIONS (RU / UZ / EN) =====
var I18N = {
    ru: {
        page_title: 'Детский сад 190-й — Официальный сайт',
        logo_text: 'Детский сад 190-й',
        nav_aria: 'Основная навигация',
        language_aria: 'Выбор языка',
        nav_programs: 'Программы',
        nav_about: 'О нас',
        nav_location: 'Как найти',
        nav_contacts: 'Контакты',
        page_tabs_aria: 'Разделы сайта',
        tab_about: 'О нас',
        tab_cartoons: 'Мультики',
        cartoons_tag: 'Для всей семьи',
        cartoons_title: 'Мультики',
        cartoons_subtitle: 'Полезные и интересные мультфильмы для детей нашего сада.',
        cartoon_filter_aria: 'Фильтр мультфильмов',
        cartoon_filter_all: 'Все',
        cartoon_filter_uz: 'Узбекские',
        cartoon_filter_ru: 'Русские',
        cartoon_filter_en: 'Английские',
        cartoon_badge_uz: 'Узбекский',
        cartoon_badge_ru: 'Русский',
        cartoon_badge_en: 'Английский',
        cartoon_1_title: 'Бек и Лола — Ягнёнок',
        cartoon_1_desc: 'Добрая история о Беке, Лоле и маленьком ягнёнке.',
        cartoon_2_title: 'Яшил Макон — На отдыхе',
        cartoon_2_desc: 'Приключение о весёлом отдыхе и заботе о природе.',
        cartoon_3_title: 'Рустам и Саид (серии 1–3)',
        cartoon_3_desc: 'Три истории о приключениях друзей Рустама и Саида.',
        cartoon_4_title: 'Пять маленьких малышей',
        cartoon_4_desc: 'Весёлые песенки для малышей и всей семьи.',
        cartoon_5_title: 'Трям! Здравствуйте!',
        cartoon_5_desc: 'Сказочная история о дружбе и добрых встречах.',
        cartoon_6_title: 'Петушок — Золотой гребешок',
        cartoon_6_desc: 'Народная сказка о храбром петушке и его золотом гребешке.',
        cartoon_7_title: 'Первый урок — Сказка о медвежатах',
        cartoon_7_desc: 'Добрая сказка о медвежатах и их первом уроке.',
        cartoon_8_title: 'Мама для мамонтёнка и Крошка Енот',
        cartoon_8_desc: 'Две добрые истории о дружбе, семье и поиске близких.',
        cartoon_9_title: 'Колёса автобуса (Wheels on the Bus)',
        cartoon_9_desc: 'Весёлая песенка про колёса, которые крутятся снова и снова.',
        cartoon_10_title: 'Тик-так, часики (Hickory Dickory Dock)',
        cartoon_10_desc: 'Ритмичная песенка о мышонке, часах и времени.',
        cartoon_11_title: 'Учим цвета с шариками (Learn Colors)',
        cartoon_11_desc: 'Знакомимся с цветами вместе с яркими шариками.',
        cartoon_12_title: 'Части лица (This Is My Head)',
        cartoon_12_desc: 'Простая песенка, которая знакомит с частями лица.',
        login_btn: 'Войти',
        hero_badge: 'С 1980 года',
        hero_title: 'Детский сад 190-й',
        hero_subtitle: 'Тёплый дом для вашего ребёнка, где каждый день наполнен открытием, игрой и заботой.',
        hero_btn_programs: 'Наши программы',
        hero_btn_contact: 'Связаться с нами',
        stat_children_value: '400+',
        stat_children: 'Детей',
        stat_groups_value: '14',
        stat_groups: 'Групп',
        stat_teachers_value: '25+',
        stat_teachers: 'Педагогов',
        stat_experience_value: '46+',
        stat_experience: 'Лет опыта',
        highlights_tag: 'Почему мы',
        highlights_title: 'Ваш ребёнок в надёжных руках',
        highlights_desc: 'Мы создаём безопасную и вдохновляющую среду, где каждый ребёнок раскрывает свой потенциал.',
        hl1_title: 'Творческое развитие',
        hl1_desc: 'Рисование, лепка, музыка и театр — раскрываем креативность каждого ребёнка через игровые занятия.',
        hl2_title: 'Раннее обучение',
        hl2_desc: 'Буквы, цифры, логика и речь — мягкая подготовка к школе в игровой форме без стресса.',
        hl3_title: 'Здоровое питание',
        hl3_desc: 'Свежие блюда из натуральных продуктов, составленные с учётом возрастных потребностей каждого ребёнка.',
        hl4_title: 'Активный отдых',
        hl4_desc: 'Просторные площадки, спортивный зал и ежедневная физкультура на свежем воздухе.',
        hl5_title: 'Медицинский контроль',
        hl5_desc: 'Штатный врач и медсестра следят за здоровьем каждого ребёнка каждый день.',
        hl6_title: 'Адаптация с заботой',
        hl6_desc: 'Индивидуальный подход к каждому ребёнку при поступлении — мягкое и бережное вхождение в коллектив.',
        programs_tag: 'Программы',
        programs_title: 'Занятия по возрасту',
        programs_desc: 'Каждая возрастная группа имеет свою программу, разработанную педагогами и психологами.',
        age_division_text: 'В нашем саду <strong>14 групп</strong>, разделённых на <strong>4 возрастные категории</strong>:<br>Трёхлетки (3–4 года) · Четырёхлетки (4–5 лет) · Пятилетки (5–6 лет) · Шестилетки (6–7 лет)',
        p1_badge: '4 группы',
        p1_age: '3 — 4 года',
        p1_title: 'Трёхлетки',
        p1_desc: 'Нежная адаптация к саду, сенсорное познание мира, первые слова и эмоции, развитие мелкой моторики и совместной игры.',
        p1_f1: '🧩 Сенсорное познание',
        p1_f2: '✋ Мелкая моторика',
        p1_f3: '🗣 Речь и словарный запас',
        p1_f4: '🤗 Мягкая адаптация',
        p1_f5: '😊 Распознавание эмоций',
        p1_f6: '🤝 Совместная игра',
        p2_badge: '4 группы',
        p2_age: '4 — 5 лет',
        p2_title: 'Четырёхлетки',
        p2_desc: 'Первые шаги в логике и счёте, творческое рисование и лепка, музыкальный ритм, общение в малых командах и навыки наблюдения.',
        p2_f1: '🔢 Ранняя логика и счёт',
        p2_f2: '🎨 Творческое рисование и лепка',
        p2_f3: '🎵 Музыкальный ритм',
        p2_f4: '💬 Общение в малых командах',
        p2_f5: '👀 Любопытство и наблюдение',
        p3_badge: '3 группы',
        p3_age: '5 — 6 лет',
        p3_title: 'Пятилетки',
        p3_desc: 'Подготовка к грамоте и фонематический слух, основы математики, связная речь и рассказывание, самостоятельность и групповые проекты.',
        p3_f1: '📖 Предграмотность и фонематика',
        p3_f2: '📐 Основы математики',
        p3_f3: '🎭 Рассказывание и связная речь',
        p3_f4: '🌱 Независимость и самообслуживание',
        p3_f5: '📋 Групповые проектные задачи',
        p4_badge: '3 группы',
        p4_age: '6 — 7 лет',
        p4_title: 'Шестилетки',
        p4_desc: 'Комплексная подготовка к школе: чтение и письмо, логические задачи, концентрация и настойчивость, командная работа и самоорганизация.',
        p4_f1: '📚 Комплексная подготовка к школе',
        p4_f2: '✏️ Чтение и письмо',
        p4_f3: '🧩 Логические задачи',
        p4_f4: '🎯 Концентрация и настойчивость',
        p4_f5: '🤝 Командная работа и самоорганизация',
        gallery_tag: 'Галерея',
        gallery_title: 'Жизнь нашего сада',
        gal1: 'Прогулки и игры на свежем воздухе',
        gal2: 'Творческие занятия',
        gal3: 'Детские активности',
        gal4: 'Чтение и обучение',
        gal5: 'Развивающие игры',
        geo_tag: 'Расположение',
        geo_title: 'Как нас найти',
        geo_desc: 'Мы расположены в районе Машрабув, Ташкент, рядом с МИОС и другими образовательными учреждениями.',
        geo_address_title: '📍 Адрес',
        geo_address: '86MX+2PH, Ташкент, Toshkent',
        geo_address_note: 'Район Машрабув, рядом с МИОС (Международная школа)',
        geo_surroundings_title: '🏫 Окрестности',
        geo_surroundings_desc: 'Рядом с нами расположены <strong>МИОС</strong> (Международная школа), парковые зоны, магазины и медицинские учреждения. Удобная транспортная развязка и пешеходные маршруты.',
        geo_transport_title: '🚌 Транспорт',
        geo_transport_1: 'Остановка общественного транспорта в 5 минутах ходьбы.',
        geo_transport_2: 'Удобный подъезд для автомобилей, парковка у входа.',
        geo_hours_title: '🕐 Режим работы',
        geo_hours_1: 'Понедельник — Пятница: <strong>07:30 — 18:00</strong>',
        geo_hours_2: 'Суббота — Воскресенье: <strong>выходной</strong>',
        faq_tag: 'Вопросы',
        faq_title: 'Часто задаваемые вопросы',
        faq1_q: 'Как записать ребёнка в детский сад?',
        faq1_a: 'Для записи необходимо обратиться в приёмную сада с паспортом родителя, свидетельством о рождении ребёнка и медицинской картой. Запись ведётся с января по март на следующий год.',
        faq2_q: 'Какой режим дня в саду?',
        faq2_a: 'Приём детей с 08:00. Завтрак в 10:00, занятия, прогулка, обед в 12:00, тихий час, полдник в 16:00. Забирают детей с 17:00 до 18:00.',
        faq3_q: 'Организовано ли питание?',
        faq3_a: 'Да, в саду организовано питание: завтрак, обед и полдник. Меню составлено с учётом возрастных потребностей и обновляется еженедельно. Учитываем аллергии и особые потребности.',
        faq4_q: 'Есть ли дополнительные занятия?',
        faq4_a: 'Да, мы предлагаем дополнительные занятия: английский язык, шахматы, танцы, «Почемучка», логопед (при необходимости). Занятия проводятся после тихого часа.',
        faq5_q: 'Как проходит адаптация нового ребёнка?',
        faq5_a: 'Адаптация проходит постепенно: в первую неделю ребёнок проводит в саду 2–3 часа с родителем, затем время постепенно увеличивается. За каждым новым ребёнком закрепляется воспитатель-наставник.',
        contacts_tag: 'Контакты',
        contacts_title: 'Свяжитесь с нами',
        contacts_desc: 'Мы всегда рады ответить на ваши вопросы и пригласить вас на экскурсию.',
        contact_phone_title: 'Телефон',
        contact_phone: '+998774026666 +998970071441',
        contact_phone_link: 'tel:+998774026666',
        contact_email_title: 'Электронная почта',
        contact_email: 'uchqun190mtm@gmail.com',
        contact_email_link: 'mailto:uchqun190mtm@gmail.com',
        contact_address_title: 'Адрес',
        contact_address: '86MX+2PH, Ташкент, Toshkent',
        contact_map_link: 'https://maps.app.goo.gl/XFRPus7bv3YdDBfe9',
        contact_social_title: 'Социальные сети',
        footer_logo: 'Детский сад 190-й',
        footer_copy: '© 2024 Детский сад 190-й. Все права защищены.'
    },
    uz: {
        page_title: '190-sonli bolalar boğçasi — Rasmiy veb-sahifa',
        logo_text: '190-sonli bolalar boğçasi',
        nav_aria: 'Asosiy navigatsiya',
        language_aria: 'Tilni tanlaş',
        nav_programs: 'Dasturlar',
        nav_about: 'Biz haqimizda',
        nav_location: 'Qanday topiş mumkin',
        nav_contacts: 'Aloqa',
        page_tabs_aria: 'Sayt bölimlari',
        tab_about: 'Biz haqimizda',
        tab_cartoons: 'Multfilmlar',
        cartoons_tag: 'Butun oila uçun',
        cartoons_title: 'Multfilmlar',
        cartoons_subtitle: 'Boğçamiz bolalari uçun foydali va qiziqarli multfilmlar.',
        cartoon_filter_aria: 'Multfilmlarni filtrlaş',
        cartoon_filter_all: 'Barçasi',
        cartoon_filter_uz: 'Özbekça',
        cartoon_filter_ru: 'Rusça',
        cartoon_filter_en: 'Inglizça',
        cartoon_badge_uz: 'Özbekça',
        cartoon_badge_ru: 'Rusça',
        cartoon_badge_en: 'Inglizça',
        cartoon_1_title: 'Bek va Lola — Qözichoq',
        cartoon_1_desc: 'Bek, Lola va kiçkina qözichoq haqidagi mehribon hikoya.',
        cartoon_2_title: 'Yaşil Makon — Dam olişga çiqqanda',
        cartoon_2_desc: 'Quvnoq dam oliş va tabiatni asraş haqidagi sarguzaşt.',
        cartoon_3_title: 'Rustam va Said (1–3-qismlar)',
        cartoon_3_desc: 'Döstlar Rustam va Saidning sarguzaştları haqidagi uçta hikoya.',
        cartoon_4_title: 'Beşta Kiçkina Çaqaloq',
        cartoon_4_desc: 'Kiçkintoylar va butun oila uçun quvnoq qöşiqlar.',
        cartoon_5_title: 'Tryam! Assalomu alaykum!',
        cartoon_5_desc: 'Döstlik va mehribon uçraşuvlar haqidagi ertak.',
        cartoon_6_title: 'Xörozça — Oltin toj',
        cartoon_6_desc: 'Jasur xörozça va uning oltin toji haqidagi xalq ertagi.',
        cartoon_7_title: 'Birinçi dars — Ayiqçalar haqida ertak',
        cartoon_7_desc: 'Ayiqçalar va ularning birinçi darsi haqidagi mehribon ertak.',
        cartoon_8_title: 'Mamontça uçun ona va Kiçkina Yenot',
        cartoon_8_desc: 'Döstlik, oila va yaqinlarini izlaş haqidagi ikki mehribon hikoya.',
        cartoon_9_title: 'Avtobus ğildiraklari (Wheels on the Bus)',
        cartoon_9_desc: 'Qayta-qayta aylanadigan ğildiraklar haqidagi quvnoq qöşiğ.',
        cartoon_10_title: 'Soat çiqqillaydi (Hickory Dickory Dock)',
        cartoon_10_desc: 'Siçqonça, soat va vaqt haqidagi ritmik qöşiğ.',
        cartoon_11_title: 'Koptoklar bilan ranglarni örganamiz',
        cartoon_11_desc: 'Rang-barang koptoklar bilan ranglarni örganamiz.',
        cartoon_12_title: 'Yuz qismlari (This Is My Head)',
        cartoon_12_desc: 'Yuz qismlari bilan tanıştiradigan sodda qöşiğ.',
        login_btn: 'Kiriş',
        hero_badge: '1980-yildan beri',
        hero_title: '190-sonli bolalar boğçasi',
        hero_subtitle: 'Farzandingiz uçun iliq uy, har bir kuni kaşfiyot, öyin va ğamxörlik bilan töla.',
        hero_btn_programs: 'Bizning dasturlarimiz',
        hero_btn_contact: 'Biz bilan boğlaning',
        stat_children_value: '400+',
        stat_children: 'Bolalar',
        stat_groups_value: '14',
        stat_groups: 'Guruhlar',
        stat_teachers_value: '25+',
        stat_teachers: 'Pedagoglar',
        stat_experience_value: '46+',
        stat_experience: 'Yillik tajriba',
        highlights_tag: 'Nega biz',
        highlights_title: 'Farzandingiz işonçli qölda',
        highlights_desc: 'Biz har bir farzand öz salohiyatini oçadigan xavfsiz va ilhomlantiruvchi muhit yaratamiz.',
        hl1_title: 'Ijodiy rivojlanish',
        hl1_desc: 'Rasm çiziş, loy bilan işlaş, musiqa va teatr — har bir farzandning ijodkorligini öyin maşğulotlari orqali oçamiz.',
        hl2_title: 'Erta taʼlim',
        hl2_desc: 'Harflar, raqamlar, mantiq va nutq — maktabga stressiz öyin şaklida yumşoq tayyorgarlik.',
        hl3_title: 'Soğlom ovqatlanış',
        hl3_desc: 'Har bir farzandning yoşga mos ehtiyojlarini hisobga olgan holda tayyorlangan tabiiy mahsulotlardan yangi taomlar.',
        hl4_title: 'Faol dam oliş',
        hl4_desc: 'Keng maydonlar, sport zali va har kuni köçada jismoniy tarbiya.',
        hl5_title: 'Tibbiy nazorat',
        hl5_desc: 'Doimiy şifokor va hamşira har kuni har bir farzandning salomatligini kuzatadi.',
        hl6_title: 'Ğamxörlik bilan moslaşiş',
        hl6_desc: 'Qabul qilişda har bir farzandga individual yondaşuv — jamoaga yumşoq va ehtiyotkorlik bilan kiriş.',
        programs_tag: 'Dasturlar',
        programs_title: 'Yoşga köra maşğulotlar',
        programs_desc: 'Har bir yoş guruhi pedagoglar va psixologlar tomonidan işlab çiqilgan öz dasturiga ega.',
        age_division_text: 'Bizning boğçamizda <strong>14 ta guruh</strong> mavjud, ular <strong>4 ta yoş kategoriyasiga</strong> bölungan:<br>Uç yoşli (3–4 yoş) · Tört yoşli (4–5 yoş) · Beş yoşli (5–6 yoş) · Olti yoşli (6–7 yoş)',
        p1_badge: '4 ta guruh',
        p1_age: '3 — 4 yoş',
        p1_title: 'Uç yoşli',
        p1_desc: 'Boğçaga nozik moslaşiş, dunyoni sezgi orqali taniş, birinçi sözlar va his-tuyğular, mayda motorika va birgalikdagi öyin rivoji.',
        p1_f1: '🧩 Sezgi orqali taniş',
        p1_f2: '✋ Mayda motorika',
        p1_f3: '🗣 Nutq va söz boyligi',
        p1_f4: '🤗 Yumşoq moslaşiş',
        p1_f5: '😊 His-tuyğularni taniş',
        p1_f6: '🤝 Birgalikdagi öyin',
        p2_badge: '4 ta guruh',
        p2_age: '4 — 5 yoş',
        p2_title: 'Tört yoşli',
        p2_desc: 'Mantiq va hisoblaşdagi birinçi qadamlar, ijodiy rasm çiziş va loy bilan işlaş, musiqa ritmi, kiçik jamoalarda muloqot va kuzatiş könikmalari.',
        p2_f1: '🔢 Erta mantiq va hisoblaş',
        p2_f2: '🎨 Ijodiy rasm çiziş va loy bilan işlaş',
        p2_f3: '🎵 Musiqa ritmi',
        p2_f4: '💬 Kiçik jamoalarda muloqot',
        p2_f5: '👀 Qiziqiş va kuzatiş',
        p3_badge: '3 ta guruh',
        p3_age: '5 — 6 yoş',
        p3_title: 'Beş yoşli',
        p3_desc: 'Savodxonlikka tayyorgarlik va fonematik eşitiş, matematika asoslari, boğliq nutq va hikoya qiliş, mustaqillik va guruh loyihalari.',
        p3_f1: '📖 Savodxonlikka tayyorgarlik va fonematika',
        p3_f2: '📐 Matematika asoslari',
        p3_f3: '🎭 Hikoya qiliş va boğliq nutq',
        p3_f4: '🌱 Mustaqillik va özini-özi xizmat qiliş',
        p3_f5: '📋 Guruh loyiha vazifalari',
        p4_badge: '3 ta guruh',
        p4_age: '6 — 7 yoş',
        p4_title: 'Olti yoşli',
        p4_desc: 'Maktabga kompleks tayyorgarlik: öqiş va yoziş, mantiqiy masalalar, konsentratsiya va barqarorlik, jamoada işlaş va özini-taşkil etiş.',
        p4_f1: '📚 Maktabga kompleks tayyorgarlik',
        p4_f2: '✏️ Öqiş va yoziş',
        p4_f3: '🧩 Mantiqiy masalalar',
        p4_f4: '🎯 Konsentratsiya va barqarorlik',
        p4_f5: '🤝 Jamoada işlaş va özini-taşkil etiş',
        gallery_tag: 'Galereya',
        gallery_title: 'Bizning boğçamiz hayoti',
        gal1: 'Toza havoda sayr va öyinlar',
        gal2: 'Ijodiy maşğulotlar',
        gal3: 'Bolalar faolligi',
        gal4: "Öqiş va ta'lim",
        gal5: 'Rivojlantiruvçi öyinlar',
        geo_tag: 'Joylaşuv',
        geo_title: 'Bizni qanday topiş mumkin',
        geo_desc: 'Biz Toşkent, Maşrabuv tumani, MIOS va boşqa taʼlim muassasalari yaqinida joylaşganmiz.',
        geo_address_title: '📍 Manzil',
        geo_address: '86MX+2PH, Ташкент, Toshkent',
        geo_address_note: 'Maşrabuv tumani, MIOS (Xalqaro maktab) yaqinida',
        geo_surroundings_title: '🏫 Atrof-muhit',
        geo_surroundings_desc: 'Bizning yaqinimizda <strong>MIOS</strong> (Xalqaro maktab), boğ-köça zonalar, dökonlar va tibbiy muassasalar joylaşgan. Qulay transport tuguni va piyodalar marşrutlari.',
        geo_transport_title: '🚌 Transport',
        geo_transport_1: 'Jamoat transporti töxtaş joyi 5 daqiqa piyoda masofada.',
        geo_transport_2: 'Avtomobillar uçun qulay yondaşuv, kirişda avtoturargoh.',
        geo_hours_title: '🕐 İş vaqti',
        geo_hours_1: 'Duşanba — Juma: <strong>07:30 — 18:00</strong>',
        geo_hours_2: 'Şanba — Yakşanba: <strong>dam oliş kuni</strong>',
        faq_tag: 'Savollar',
        faq_title: 'Köp söraladigan savollar',
        faq1_q: 'Farzandni boğçaga qanday yozdiriş mumkin?',
        faq1_a: 'Yozdiriş uçun ota-onaning pasporti, farzandning tuğilganligi haqidagi guvohnoma va tibbiy kartasi bilan boğçaning qabulxonasiga murojaat qiliş kerak. Keyingi yil uçun yoziş yanvar-mart oylarida amalga oşiriladi.',
        faq2_q: 'Boğçada qanday kun tartibi bor?',
        faq2_a: 'Bolalarni qabul qiliş 08:00 dan. Nonuşta 10:00 da, maşğulotlar, sayr, tuşlik 12:00 da, tinç soat, tuşlikdan keyingi ovqat 16:00 da. Bolalarni olib ketiş 17:00 dan 18:00 gaça.',
        faq3_q: 'Ovqatlanış taşkil etilganmi?',
        faq3_a: 'Ha, boğçada ovqatlanış taşkil etilgan: nonuşta, tuşlik va tuşlikdan keyingi ovqat. Menyu yoşga mos ehtiyojlarni hisobga olgan holda tuzilgan va har hafta yangilanadi. Allergiyalar va maxsus ehtiyojlar hisobga olinadi.',
        faq4_q: 'Qöşimça maşğulotlar bormi?',
        faq4_a: 'Ha, biz qöşimça maşğulotlarni taklif qilamiz: ingliz tili, şaxmat, raqs, «Poçemuçka», logoped (kerak bölganida). Maşğulotlar tinç soatdan keyin ötkaziladi.',
        faq5_q: 'Yangi farzandning moslaşuvi qanday ötadi?',
        faq5_a: 'Moslaşuv bosqiçma-bosqiç ötadi: birinçi haftada farzand ota-ona bilan boğçada 2–3 soat ötkazadi, keyin vaqt asta-sekin ortadi. Har bir yangi farzandga tarbiyachi-murabbiy biriktiriladi.',
        contacts_tag: 'Aloqa',
        contacts_title: 'Biz bilan boğlaning',
        contacts_desc: 'Biz doimo savollaringizga javob beriş va sizni ekskursiyaga taklif qilişdan xursandmiz.',
        contact_phone_title: 'Telefon',
        contact_phone: '+998774026666 +998970071441',
        contact_phone_link: 'tel:+998774026666',
        contact_email_title: 'Elektron poçta',
        contact_email: 'uchqun190mtm@gmail.com',
        contact_email_link: 'mailto:uchqun190mtm@gmail.com',
        contact_address_title: 'Manzil',
        contact_address: '86MX+2PH, Ташкент, Toshkent',
        contact_map_link: 'https://maps.app.goo.gl/XFRPus7bv3YdDBfe9',
        contact_social_title: 'Ijtimoiy tarmoqlar',
        footer_logo: '190-sonli bolalar boğçasi',
        footer_copy: '© 2024 190-sonli bolalar boğçasi. Barça huquqlar himoyalangan.'
    },
    en: {
        page_title: 'Kindergarten No. 190 — Official Website',
        logo_text: 'Kindergarten No. 190',
        nav_aria: 'Main navigation',
        language_aria: 'Select language',
        nav_programs: 'Programs',
        nav_about: 'About Us',
        nav_location: 'Find Us',
        nav_contacts: 'Contacts',
        page_tabs_aria: 'Page sections',
        tab_about: 'About Us',
        tab_cartoons: 'Cartoons',
        cartoons_tag: 'For the Whole Family',
        cartoons_title: 'Cartoons',
        cartoons_subtitle: 'Useful and entertaining cartoons for the children in our kindergarten.',
        cartoon_filter_aria: 'Filter cartoons',
        cartoon_filter_all: 'All',
        cartoon_filter_uz: 'Uzbek',
        cartoon_filter_ru: 'Russian',
        cartoon_filter_en: 'English',
        cartoon_badge_uz: 'Uzbek',
        cartoon_badge_ru: 'Russian',
        cartoon_badge_en: 'EN',
        cartoon_1_title: 'Bek and Lola — Little Lamb',
        cartoon_1_desc: 'A kind story about Bek, Lola, and a little lamb.',
        cartoon_2_title: 'Yashil Makon — On Vacation',
        cartoon_2_desc: 'An adventure about a fun holiday and caring for nature.',
        cartoon_3_title: 'Rustam and Said (Episodes 1–3)',
        cartoon_3_desc: 'Three stories about the adventures of friends Rustam and Said.',
        cartoon_4_title: 'Five Little Babies',
        cartoon_4_desc: 'Cheerful songs for little ones and the whole family.',
        cartoon_5_title: 'Tryam! Hello!',
        cartoon_5_desc: 'A fairy tale about friendship and kind encounters.',
        cartoon_6_title: 'The Cockerel with the Golden Comb',
        cartoon_6_desc: 'A folk tale about a brave cockerel and his golden comb.',
        cartoon_7_title: 'The First Lesson — A Tale About Bear Cubs',
        cartoon_7_desc: 'A kind tale about bear cubs and their first lesson.',
        cartoon_8_title: 'Mama for a Baby Mammoth & Little Raccoon',
        cartoon_8_desc: 'Two kind stories about friendship, family, and finding loved ones.',
        cartoon_9_title: 'Wheels on the Bus',
        cartoon_9_desc: 'A cheerful song about the wheels that go round and round.',
        cartoon_10_title: 'Hickory Dickory Dock',
        cartoon_10_desc: 'A rhythmic song about a mouse, a clock, and time.',
        cartoon_11_title: 'Learn Colors with Balls',
        cartoon_11_desc: 'Explore colors with a collection of bright balls.',
        cartoon_12_title: 'This Is My Head — Face Parts',
        cartoon_12_desc: 'A simple song introducing the parts of the face.',
        login_btn: 'Login',
        hero_badge: 'Since 1980',
        hero_title: 'Kindergarten No. 190',
        hero_subtitle: 'A warm home for your child, where every day is filled with discovery, play, and care.',
        hero_btn_programs: 'Our Programs',
        hero_btn_contact: 'Contact Us',
        stat_children_value: '400+',
        stat_children: 'Children',
        stat_groups_value: '14',
        stat_groups: 'Groups',
        stat_teachers_value: '25+',
        stat_teachers: 'Teachers',
        stat_experience_value: '46+',
        stat_experience: 'Years of Experience',
        highlights_tag: 'Why Us',
        highlights_title: 'Your Child Is in Safe Hands',
        highlights_desc: 'We create a safe and inspiring environment where every child unlocks their potential.',
        hl1_title: 'Creative Development',
        hl1_desc: 'Drawing, modeling, music, and theater — we unlock every child\'s creativity through play-based activities.',
        hl2_title: 'Early Education',
        hl2_desc: 'Letters, numbers, logic, and speech — gentle school preparation in a playful, stress-free format.',
        hl3_title: 'Healthy Nutrition',
        hl3_desc: 'Fresh dishes from natural products, designed with each child\'s age-specific needs in mind.',
        hl4_title: 'Active Recreation',
        hl4_desc: 'Spacious playgrounds, a gym, and daily outdoor physical activities.',
        hl5_title: 'Medical Supervision',
        hl5_desc: 'A full-time doctor and nurse monitor every child\'s health every day.',
        hl6_title: 'Careful Adaptation',
        hl6_desc: 'An individual approach to each child upon enrollment — a gentle and careful entry into the group.',
        programs_tag: 'Programs',
        programs_title: 'Activities by Age',
        programs_desc: 'Each age group has its own program developed by educators and psychologists.',
        age_division_text: 'Our kindergarten has <strong>14 groups</strong>, divided into <strong>4 age categories</strong>:<br>Three-Year-Olds (3–4 years) · Four-Year-Olds (4–5 years) · Five-Year-Olds (5–6 years) · Six-Year-Olds (6–7 years)',
        p1_badge: '4 groups',
        p1_age: '3 — 4 years',
        p1_title: 'Three-Year-Olds',
        p1_desc: 'Gentle adaptation to kindergarten, sensory exploration of the world, first words and emotions, fine motor skills and collaborative play development.',
        p1_f1: '🧩 Sensory Exploration',
        p1_f2: '✋ Fine Motor Skills',
        p1_f3: '🗣 Speech & Vocabulary',
        p1_f4: '🤗 Gentle Adaptation',
        p1_f5: '😊 Emotion Recognition',
        p1_f6: '🤝 Collaborative Play',
        p2_badge: '4 groups',
        p2_age: '4 — 5 years',
        p2_title: 'Four-Year-Olds',
        p2_desc: 'First steps in logic and counting, creative drawing and modeling, musical rhythm, communication in small teams, and observation skills.',
        p2_f1: '🔢 Early Logic & Counting',
        p2_f2: '🎨 Creative Drawing & Modeling',
        p2_f3: '🎵 Musical Rhythm',
        p2_f4: '💬 Small-Team Communication',
        p2_f5: '👀 Curiosity & Observation',
        p3_badge: '3 groups',
        p3_age: '5 — 6 years',
        p3_title: 'Five-Year-Olds',
        p3_desc: 'Pre-literacy and phonemic awareness, math foundations, coherent speech and storytelling, independence, and group projects.',
        p3_f1: '📖 Pre-Literacy & Phonemics',
        p3_f2: '📐 Math Foundations',
        p3_f3: '🎭 Storytelling & Coherent Speech',
        p3_f4: '🌱 Independence & Self-Care',
        p3_f5: '📋 Group Project Tasks',
        p4_badge: '3 groups',
        p4_age: '6 — 7 years',
        p4_title: 'Six-Year-Olds',
        p4_desc: 'Comprehensive school readiness: reading and writing, logical problem-solving, focus and perseverance, teamwork, and self-organization.',
        p4_f1: '📚 Comprehensive School Readiness',
        p4_f2: '✏️ Reading & Writing',
        p4_f3: '🧩 Logical Problem-Solving',
        p4_f4: '🎯 Focus & Perseverance',
        p4_f5: '🤝 Teamwork & Self-Organization',
        gallery_tag: 'Gallery',
        gallery_title: 'Life at Our Kindergarten',
        gal1: 'Outdoor Walks and Games',
        gal2: 'Creative Activities',
        gal3: 'Kids Activities',
        gal4: 'Reading and Learning',
        gal5: 'Educational Games',
        geo_tag: 'Location',
        geo_title: 'How to Find Us',
        geo_desc: 'We are located in the Mashrabuv district of Tashkent, near MIOS and other educational institutions.',
        geo_address_title: '📍 Address',
        geo_address: '86MX+2PH, Ташкент, Toshkent',
        geo_address_note: 'Mashrabuv district, near MIOS (International School)',
        geo_surroundings_title: '🏫 Surroundings',
        geo_surroundings_desc: 'Near us are <strong>MIOS</strong> (International School), park areas, shops, and medical facilities. Convenient transport links and pedestrian routes.',
        geo_transport_title: '🚌 Transport',
        geo_transport_1: 'Public transport stop is a 5-minute walk away.',
        geo_transport_2: 'Convenient car access, parking at the entrance.',
        geo_hours_title: '🕐 Working Hours',
        geo_hours_1: 'Monday — Friday: <strong>07:30 — 18:00</strong>',
        geo_hours_2: 'Saturday — Sunday: <strong>closed</strong>',
        faq_tag: 'Questions',
        faq_title: 'Frequently Asked Questions',
        faq1_q: 'How to enroll a child in kindergarten?',
        faq1_a: 'To enroll, visit the kindergarten office with a parent\'s passport, the child\'s birth certificate, and medical card. Enrollment runs from January to March for the following year.',
        faq2_q: 'What is the daily schedule?',
        faq2_a: 'Drop-off from 08:00. Breakfast at 10:00, classes and outdoor walk, lunch at 12:00, quiet time, afternoon snack at 16:00. Pickup from 17:00 to 18:00.',
        faq3_q: 'Is meals provided?',
        faq3_a: 'Yes, meals are provided at kindergarten: breakfast, lunch, and afternoon snack. The menu is designed with age-specific needs in mind and updated weekly. Allergies and special needs are accommodated.',
        faq4_q: 'Are there extra-curricular activities?',
        faq4_a: 'Yes, we offer extra activities: English, chess, dance, "Pochemuchka" (Curious Kids), and speech therapist (when needed). Classes are held after quiet time.',
        faq5_q: 'How does a new child\'s adaptation work?',
        faq5_a: 'Adaptation is gradual: in the first week, the child spends 2–3 hours at kindergarten with a parent, then the time gradually increases. Each new child is assigned a mentor teacher.',
        contacts_tag: 'Contacts',
        contacts_title: 'Get in Touch',
        contacts_desc: 'We are always happy to answer your questions and invite you for a tour.',
        contact_phone_title: 'Phone',
        contact_phone: '+998774026666 +998970071441',
        contact_phone_link: 'tel:+998774026666',
        contact_email_title: 'Email',
        contact_email: 'uchqun190mtm@gmail.com',
        contact_email_link: 'mailto:uchqun190mtm@gmail.com',
        contact_address_title: 'Address',
        contact_address: '86MX+2PH, Ташкент, Toshkent',
        contact_map_link: 'https://maps.app.goo.gl/XFRPus7bv3YdDBfe9',
        contact_social_title: 'Social Media',
        footer_logo: 'Kindergarten No. 190',
        footer_copy: '© 2024 Kindergarten No. 190. All rights reserved.'
    }
};

function initializeLandingPage() {

    // --- About and cartoons tabs ---
    var aboutSections = document.querySelectorAll('#hero, #about, #programs, .gallery-strip, #geolocation, #faq, #contacts');
    var cartoonsSection = document.getElementById('cartoons-section');
    var pageTabs = document.querySelectorAll('.page-tab');
    var cartoonCards = document.querySelectorAll('.cartoon-card');

    function restoreCartoonFrame(frame) {
        if (frame.dataset.embedSrc) {
            frame.src = frame.dataset.embedSrc;
            delete frame.dataset.embedSrc;
        }
    }

    function pauseCartoonFrame(frame) {
        if (frame.src && frame.src !== 'about:blank') {
            frame.dataset.embedSrc = frame.src;
            frame.src = 'about:blank';
        }
    }

    function setActiveTab(tab) {
        pageTabs.forEach(function (button) {
            var isActive = button.dataset.tab === tab;
            button.classList.toggle('active', isActive);
            button.setAttribute('aria-selected', isActive ? 'true' : 'false');
        });

        aboutSections.forEach(function (section) {
            section.hidden = tab !== 'about';
        });
        if (cartoonsSection) {
            cartoonsSection.hidden = tab !== 'cartoons';
        }

        cartoonCards.forEach(function (card) {
            var frame = card.querySelector('iframe');
            if (!frame) return;
            if (tab !== 'cartoons' || card.classList.contains('is-filtered-out')) {
                pauseCartoonFrame(frame);
            } else {
                restoreCartoonFrame(frame);
            }
        });
    }

    pageTabs.forEach(function (button) {
        button.addEventListener('click', function () {
            setActiveTab(button.dataset.tab);
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
    });
    setActiveTab('about');

    document.querySelectorAll('.cartoon-filter').forEach(function (button) {
        button.addEventListener('click', function () {
            var language = button.dataset.cartoonLang;
            document.querySelectorAll('.cartoon-filter').forEach(function (filter) {
                var isActive = filter === button;
                filter.classList.toggle('active', isActive);
                filter.setAttribute('aria-pressed', isActive ? 'true' : 'false');
            });

            cartoonCards.forEach(function (card) {
                var matches = language === 'all'
                    ? ['uz', 'ru', 'en'].indexOf(card.dataset.lang) !== -1
                    : card.dataset.lang === language;
                card.classList.toggle('is-filtered-out', !matches);
                var frame = card.querySelector('iframe');
                if (!frame) return;
                if (!matches || (cartoonsSection && cartoonsSection.hidden)) {
                    pauseCartoonFrame(frame);
                } else {
                    restoreCartoonFrame(frame);
                }
            });
        });
    });

    // --- Top bar scroll shadow ---
    var topBar = document.querySelector('.top-bar');
    if (topBar) {
        window.addEventListener('scroll', function () {
            if (window.scrollY > 10) {
                topBar.classList.add('scrolled');
            } else {
                topBar.classList.remove('scrolled');
            }
        });
    }

    // --- FAQ Accordion ---
    var faqItems = document.querySelectorAll('.faq-item');
    faqItems.forEach(function (item) {
        var question = item.querySelector('.faq-question');
        if (!question) return;

        question.addEventListener('click', function () {
            var isActive = item.classList.contains('active');

            // Close all other items
            faqItems.forEach(function (other) {
                if (other !== item) {
                    other.classList.remove('active');
                }
            });

            // Toggle current item
            if (isActive) {
                item.classList.remove('active');
            } else {
                item.classList.add('active');
            }
        });
    });

    // --- Language Switcher with Full i18n ---
    var currentLang = 'ru';
    try {
        currentLang = localStorage.getItem('landing_lang') || 'ru';
    } catch (error) {
        // Keep the default language when browser storage is unavailable.
    }
    if (!Object.prototype.hasOwnProperty.call(I18N, currentLang)) {
        currentLang = 'ru';
    }

    function applyLanguage(lang) {
        if (!Object.prototype.hasOwnProperty.call(I18N, lang)) return;
        var dict = I18N[lang];
        currentLang = lang;
        document.documentElement.lang = lang;

        // Update all elements with data-i18n attribute
        var elements = document.querySelectorAll('[data-i18n]');
        elements.forEach(function (el) {
            var key = el.getAttribute('data-i18n');
            if (Object.prototype.hasOwnProperty.call(dict, key)) {
                el.innerHTML = dict[key];
            }
        });

        document.querySelectorAll('[data-i18n-placeholder]').forEach(function (el) {
            var key = el.getAttribute('data-i18n-placeholder');
            if (Object.prototype.hasOwnProperty.call(dict, key)) {
                el.setAttribute('placeholder', dict[key]);
            }
        });

        document.querySelectorAll('[data-i18n-attr]').forEach(function (el) {
            el.getAttribute('data-i18n-attr').split(',').forEach(function (mapping) {
                var separator = mapping.indexOf(':');
                if (separator < 1) return;

                var attribute = mapping.slice(0, separator).trim();
                var key = mapping.slice(separator + 1).trim();
                if (attribute && Object.prototype.hasOwnProperty.call(dict, key)) {
                    el.setAttribute(attribute, dict[key]);
                }
            });
        });

        // Update active state on language buttons
        document.querySelectorAll('.lang-btn').forEach(function (button) {
            button.classList.toggle('active', button.dataset.lang === lang);
        });

        try {
            localStorage.setItem('landing_lang', lang);
        } catch (error) {
            // Language switching remains available without persistent storage.
        }
    }

    // Bind each language control directly so clicks always reach the switcher.
    document.querySelectorAll('.lang-btn').forEach(function (button) {
        button.addEventListener('click', function (event) {
            event.preventDefault();
            applyLanguage(button.getAttribute('data-lang'));
        });
    });

    // Apply saved language after the click handler is ready.
    applyLanguage(currentLang);

    // --- Smooth scroll for anchor links ---
    var anchorLinks = document.querySelectorAll('a[href^="#"]');
    anchorLinks.forEach(function (link) {
        link.addEventListener('click', function (e) {
            var targetId = link.getAttribute('href');
            if (targetId === '#') return;

            var target = document.querySelector(targetId);
            if (target) {
                e.preventDefault();
                if (target.matches('#hero, #about, #programs, .gallery-strip, #geolocation, #faq, #contacts')) {
                    setActiveTab('about');
                }
                var topBarHeight = topBar ? topBar.offsetHeight : 64;
                var targetPosition = target.getBoundingClientRect().top + window.pageYOffset - topBarHeight;
                window.scrollTo({
                    top: targetPosition,
                    behavior: 'smooth'
                });
            }
        });
    });
}

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeLandingPage);
} else {
    initializeLandingPage();
}