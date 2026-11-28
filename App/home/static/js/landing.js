// ===== Landing Page JS =====

// ===== TRANSLATIONS (RU / UZ / EN) =====
var I18N = {
    ru: {
        page_title: 'Детский сад 190-й — Официальный сайт',
        logo_text: 'Детский сад 190-й',
        nav_programs: 'Программы',
        nav_about: 'О нас',
        nav_location: 'Как найти',
        nav_contacts: 'Контакты',
        login_btn: 'Войти',
        hero_badge: 'С 2003 года',
        hero_title: 'Детский сад 190-й',
        hero_subtitle: 'Тёплый дом для вашего ребёнка, где каждый день наполнен открытием, игрой и заботой.',
        hero_btn_programs: 'Наши программы',
        hero_btn_contact: 'Связаться с нами',
        stat_graduates: 'Выпускников',
        stat_groups: 'Групп',
        stat_teachers: 'Педагогов',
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
        gal3: 'Здоровое питание',
        gal4: 'Чтение и обучение',
        gal5: 'Развивающие игры',
        geo_tag: 'Расположение',
        geo_title: 'Как нас найти',
        geo_desc: 'Мы расположены в районе Машрабув, Ташкент, рядом с МИОС и другими образовательными учреждениями.',
        geo_address_title: '📍 Адрес',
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
        contact_email_title: 'Электронная почта',
        contact_address_title: 'Адрес',
        contact_social_title: 'Социальные сети',
        footer_logo: 'Детский сад 190-й',
        footer_copy: '© 2024 Детский сад 190-й. Все права защищены.'
    },
    uz: {
   page_title: '190-sonli bolalar bogʻchasi — Rasmiy veb-sahifa',
        logo_text: '190-sonli bolalar bogʻchasi',
        nav_programs: 'Dasturlar',
        nav_about: 'Biz haqimizda',
        nav_location: 'Qanday topish mumkin',
        nav_contacts: 'Aloqa',
        login_btn: 'Kirish',
        hero_badge: '2003-yildan beri',
        hero_title: '190-sonli bolalar bogʻchasi',
        hero_subtitle: 'Farzandingiz uchun iliq uy, har bir kuni kashfiyot, oʻyin va gʻamxoʻrlik bilan toʻla.',
        hero_btn_programs: 'Bizning dasturlarimiz',
        hero_btn_contact: 'Biz bilan bogʻlaning',
        stat_graduates: 'Bitiruvchilar',
        stat_groups: 'Guruhlar',
        stat_teachers: 'Pedagoglar',
        stat_experience: 'Yillik tajriba',
        highlights_tag: 'Nega biz',
        highlights_title: 'Farzandingiz ishonchli qoʻlda',
        highlights_desc: 'Biz har bir farzand oʻz salohiyatini ochadigan xavfsiz va ilhomlantiruvchi muhit yaratamiz.',
        hl1_title: 'Ijodiy rivojlanish',
        hl1_desc: 'Rasm chizish, loy bilan ishlash, musiqa va teatr — har bir farzandning ijodkorligini oʻyin mashgʻulotlari orqali ochamiz.',
        hl2_title: 'Erta taʼlim',
        hl2_desc: 'Harflar, raqamlar, mantiq va nutq — maktabga stressiz oʻyin shaklida yumshoq tayyorgarlik.',
        hl3_title: 'Sogʻlom ovqatlanish',
        hl3_desc: 'Har bir farzandning yoshga mos ehtiyojlarini hisobga olgan holda tayyorlangan tabiiy mahsulotlardan yangi taomlar.',
        hl4_title: 'Faol dam olish',
        hl4_desc: 'Keng maydonlar, sport zali va har kuni koʻchada jismoniy tarbiya.',
        hl5_title: 'Tibbiy nazorat',
        hl5_desc: 'Doimiy shifokor va hamshira har kuni har bir farzandning salomatligini kuzatadi.',
        hl6_title: 'Gʻamxoʻrlik bilan moslashish',
        hl6_desc: 'Qabul qilishda har bir farzandga individual yondashuv — jamoaga yumshoq va ehtiyotkorlik bilan kirish.',
        programs_tag: 'Dasturlar',
        programs_title: 'Yoshga koʻra mashgʻulotlar',
        programs_desc: 'Har bir yosh guruhi pedagoglar va psixologlar tomonidan ishlab chiqilgan oʻz dasturiga ega.',
        age_division_text: 'Bizning bogʻchamizda <strong>14 ta guruh</strong> mavjud, ular <strong>4 ta yosh kategoriyasiga</strong> boʻlingan:<br>Uch yoshli (3–4 yosh) · Toʻrt yoshli (4–5 yosh) · Besh yoshli (5–6 yosh) · Olti yoshli (6–7 yosh)',
        p1_badge: '4 ta guruh',
        p1_age: '3 — 4 yosh',
        p1_title: 'Uch yoshli',
        p1_desc: 'Bolgʻaga nozik moslashish, dunyoni sezgi orqali tanishish, birinchi soʻzlar va his-tuygʻular, mayda motorika va birgalikdagi oʻyin rivoji.',
        p1_f1: '🧩 Sezgi orqali tanishish',
        p1_f2: '✋ Mayda motorika',
        p1_f3: '🗣 Nutq va soʻz boyligi',
        p1_f4: '🤗 Yumshoq moslashish',
        p1_f5: '😊 His-tuygʻularni tanish',
        p1_f6: '🤝 Birgalikdagi oʻyin',
        p2_badge: '4 ta guruh',
        p2_age: '4 — 5 yosh',
        p2_title: 'Toʻrt yoshli',
        p2_desc: 'Mantiq va hisoblashdagi birinchi qadamlar, ijodiy rasm chizish va loy bilan ishlash, musiqa ritmi, kichik jamoalarda muloqot va kuzatish koʻnikmalari.',
        p2_f1: '🔢 Erta mantiq va hisoblash',
        p2_f2: '🎨 Ijodiy rasm chizish va loy bilan ishlash',
        p2_f3: '🎵 Musiqa ritmi',
        p2_f4: '💬 Kichik jamoalarda muloqot',
        p2_f5: '👀 Qiziqish va kuzatish',
        p3_badge: '3 ta guruh',
        p3_age: '5 — 6 yosh',
        p3_title: 'Besh yoshli',
        p3_desc: 'Savodxonlikka tayyorgarlik va fonematik eshitish, matematika asoslari, bogʻliq nutq va hikoya qilish, mustaqillik va guruh loyihalari.',
        p3_f1: '📖 Savodxonlikka tayyorgarlik va fonematika',
        p3_f2: '📐 Matematika asoslari',
        p3_f3: '🎭 Hikoya qilish va bogʻliq nutq',
        p3_f4: '🌱 Mustaqillik va oʻzini-oʻzi xizmat qilish',
        p3_f5: '📋 Guruh loyiha vazifalari',
        p4_badge: '3 ta guruh',
        p4_age: '6 — 7 yosh',
        p4_title: 'Olti yoshli',
        p4_desc: 'Maktabga kompleks tayyorgarlik: oʻqish va yozish, mantiqiy masalalar, konsentratsiya va barqarorlik, jamoada ishlash va oʻzini-tashkil etish.',
        p4_f1: '📚 Maktabga kompleks tayyorgarlik',
        p4_f2: '✏️ Oʻqish va yozish',
        p4_f3: '🧩 Mantiqiy masalalar',
        p4_f4: '🎯 Konsentratsiya va barqarorlik',
        p4_f5: '🤝 Jamoada ishlash va oʻzini-tashkil etish',
        gallery_tag: 'Galereya',
        gallery_title: 'Bizning bogʻchamiz hayoti',
        gal1: 'Koʻchada sayr va oʻyinlar',
        gal2: 'Ijodiy mashgʻulotlar',
        gal3: 'Sogʻlom ovqatlanish',
        gal4: 'Oʻqish va taʼlim',
        gal5: 'Rivojlantiruvchi oʻyinlar',
        geo_tag: 'Joylashuv',
        geo_title: 'Bizni qanday topish mumkin',
        geo_desc: 'Biz Toshkent, Mashrabuv tumani, MIOS va boshqa taʼlim muassasalari yaqinida joylashganmiz.',
        geo_address_title: '📍 Manzil',
        geo_address_note: 'Mashrabuv tumani, MIOS (Xalqaro maktab) yaqinida',
        geo_surroundings_title: '🏫 Atrof-muhit',
        geo_surroundings_desc: 'Bizning yaqinimizda <strong>MIOS</strong> (Xalqaro maktab), bogʻ-koʻcha zonalar, doʻkonlar va tibbiy muassasalar joylashgan. Qulay transport tuguni va piyodalar marshrutlari.',
        geo_transport_title: '🚌 Transport',
        geo_transport_1: 'Ammo transporti toʻxtash joyi 5 daqiqa piyoda masofada.',
        geo_transport_2: 'Avtomobillar uchun qulay yondashuv, kirishda avtoturargoh.',
        geo_hours_title: '🕐 Ish vaqti',
        geo_hours_1: 'Dushanba — Juma: <strong>07:30 — 18:00</strong>',
        geo_hours_2: 'Shanba — Yakshanba: <strong>dam olish kuni</strong>',
        faq_tag: 'Savollar',
        faq_title: 'Koʻp soʻraladigan savollar',
        faq1_q: 'Farzandni bolgʻaga qanday yozdirish mumkin?',
        faq1_a: 'Yozdirish uchun ota-onaning pasporti, farzandning tugʻilganligi haqidagi guvohnoma va tibbiy kartasi bilan bogʻchaning qabulxonasiga murojaat qilish kerak. Keyingi yil uchun yozish yanvar mart oylarida amalga oshiriladi.',
        faq2_q: 'Bogʻchada qanday kun tartibi bor?',
        faq2_a: 'Bolalarni qabul qilish 08:00 dan. Nonushta 10:00 da, mashgʻulotlar, sayr, tushlik 12:00 da, tinch soat, tushlikdan keyingi ovqat 16:00 da. Bolalarni olib ketish 17:00 dan 18:00 gacha.',
        faq3_q: 'Ovqatlanish tashkil etilganmi?',
        faq3_a: 'Ha, bogʻchada ovqatlanish tashkil etilgan: nonushta, tushlik va tushlikdan keyingi ovqat. Menyu yoshga mos ehtiyojlarni hisobga olgan holda tuzilgan va har hafta yangilanadi. Allergiyalar va maxsus ehtiyojlar hisobga olinadi.',
        faq4_q: 'Qoʻshimcha mashgʻulotlar bormi?',
        faq4_a: 'Ha, biz qoʻshimcha mashgʻulotlarni taklif qilamiz: ingliz tili, shaxmat, raqs, "Pochemuchka", logoped (kerak boʻlganda). Mashgʻulotlar tinch soatdan keyin oʻtkaziladi.',
        faq5_q: 'Yangi farzandning moslashuvi qanday oʻtadi?',
        faq5_a: 'Moslashish bosqichma-bosqich oʻtadi: birinchi haftada farzand ota-ona bilan bogʻchada 2–3 soat oʻtkazadi, keyin vaqt asta-sekin ortadi. Har bir yangi farzandga tarbiyachi-murabbiy biriktiriladi.',
        contacts_tag: 'Aloqa',
        contacts_title: 'Biz bilan bogʻlaning',
        contacts_desc: 'Biz doimo savollaringizga javob berish va sizni ekskursiyaga taklif qilishdan xursandmiz.',
        contact_phone_title: 'Telefon',
        contact_email_title: 'Elektron pochta',
        contact_address_title: 'Manzil',
        contact_social_title: 'Ijtimoiy tarmoqlar',
        footer_logo: '190-um bolgʻa',
        footer_copy: '© 2024 190-um bolgʻa. Barcha huquqlar himoyalangan.'
    },
    en: {
        page_title: 'Kindergarten No. 190 — Official Website',
        logo_text: 'Kindergarten No. 190',
        nav_programs: 'Programs',
        nav_about: 'About Us',
        nav_location: 'Find Us',
        nav_contacts: 'Contacts',
        login_btn: 'Login',
        hero_badge: 'Since 2003',
        hero_title: 'Kindergarten No. 190',
        hero_subtitle: 'A warm home for your child, where every day is filled with discovery, play, and care.',
        hero_btn_programs: 'Our Programs',
        hero_btn_contact: 'Contact Us',
        stat_graduates: 'Graduates',
        stat_groups: 'Groups',
        stat_teachers: 'Teachers',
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
        gal1: 'Walks and outdoor play',
        gal2: 'Creative activities',
        gal3: 'Healthy nutrition',
        gal4: 'Reading & learning',
        gal5: 'Developmental games',
        geo_tag: 'Location',
        geo_title: 'How to Find Us',
        geo_desc: 'We are located in the Mashrabuv district of Tashkent, near MIOS and other educational institutions.',
        geo_address_title: '📍 Address',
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
        contact_email_title: 'Email',
        contact_address_title: 'Address',
        contact_social_title: 'Social Media',
        footer_logo: 'Kindergarten No. 190',
        footer_copy: '© 2024 Kindergarten No. 190. All rights reserved.'
    }
};

document.addEventListener('DOMContentLoaded', function () {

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
    var langBtns = document.querySelectorAll('.lang-btn');

    // Load persisted language or default to 'ru'
    var currentLang = localStorage.getItem('landing_lang') || 'ru';

    function applyLanguage(lang) {
        var dict = I18N[lang];
        if (!dict) return;

        currentLang = lang;
        localStorage.setItem('landing_lang', lang);
        document.documentElement.lang = lang;

        // Update all elements with data-i18n attribute
        var elements = document.querySelectorAll('[data-i18n]');
        elements.forEach(function (el) {
            var key = el.getAttribute('data-i18n');
            if (dict[key] !== undefined) {
                el.innerHTML = dict[key];
            }
        });

        // Update active state on language buttons
        langBtns.forEach(function (b) {
            b.classList.remove('active');
            if (b.dataset.lang === lang) {
                b.classList.add('active');
            }
        });
    }

    // Apply saved language on page load
    applyLanguage(currentLang);

    // Bind click events on language buttons
    langBtns.forEach(function (btn) {
        btn.addEventListener('click', function () {
            applyLanguage(btn.dataset.lang);
        });
    });

    // --- Smooth scroll for anchor links ---
    var anchorLinks = document.querySelectorAll('a[href^="#"]');
    anchorLinks.forEach(function (link) {
        link.addEventListener('click', function (e) {
            var targetId = link.getAttribute('href');
            if (targetId === '#') return;

            var target = document.querySelector(targetId);
            if (target) {
                e.preventDefault();
                var topBarHeight = topBar ? topBar.offsetHeight : 64;
                var targetPosition = target.getBoundingClientRect().top + window.pageYOffset - topBarHeight;
                window.scrollTo({
                    top: targetPosition,
                    behavior: 'smooth'
                });
            }
        });
    });
});
