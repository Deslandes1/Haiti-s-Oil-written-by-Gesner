import streamlit as st
import base64
from datetime import datetime

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Haiti's Oil – Gesner Deslandes",
    page_icon="🛢️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CUSTOM CSS FOR VIBRANT COLORS AND SPINNING GLOBE ----------
def get_colorful_css():
    return """
    <style>
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #e9f5e9 100%);
    }
    .login-container {
        text-align: center;
        background: linear-gradient(145deg, #fff8e7, #fceabb);
        padding: 2.5rem;
        border-radius: 60px;
        box-shadow: 0 20px 35px rgba(0,0,0,0.2);
        max-width: 550px;
        margin: 10% auto;
        border: 2px solid #ffb347;
    }
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    @keyframes shine {
        0% { opacity: 0.6; text-shadow: 0 0 2px gold; }
        50% { opacity: 1; text-shadow: 0 0 20px orange, 0 0 5px yellow; }
        100% { opacity: 0.6; text-shadow: 0 0 2px gold; }
    }
    .spinning-icon {
        animation: spin 4s linear infinite;
        display: inline-block;
        font-size: 3.5rem;
        margin: 0 10px;
    }
    .shining-text {
        animation: shine 2s ease-in-out infinite;
        font-weight: bold;
        background: linear-gradient(45deg, #ff6b6b, #feca57, #48dbfb);
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
        font-size: 2.2rem;
    }
    div.stButton > button {
        background: linear-gradient(90deg, #ff8c00, #ff2e00);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 0.6rem 1.8rem;
        font-weight: bold;
        font-size: 1.1rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        transition: 0.3s;
    }
    div.stButton > button:hover {
        transform: scale(1.02);
        background: linear-gradient(90deg, #ff9f2e, #ff4411);
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #2c3e2f, #1e3b2a);
        border-right: 3px solid #f39c12;
    }
    [data-testid="stSidebar"] * {
        color: #ffffff !important;
    }
    .streamlit-expanderHeader {
        background: linear-gradient(95deg, #ffecd2, #fcb69f);
        border-radius: 30px;
        font-weight: bold;
        font-size: 1.2rem;
        color: #2d2d2d !important;
        border: 1px solid #ffaa44;
    }
    .streamlit-expanderHeader:hover {
        background: linear-gradient(95deg, #ffe0b5, #ffa559);
    }
    .chapter-card {
        background: rgba(255,255,240,0.95);
        border-radius: 30px;
        padding: 1rem;
        box-shadow: 0 8px 20px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    .footer {
        text-align: center;
        margin-top: 3rem;
        padding: 1rem;
        background: linear-gradient(90deg, #2ecc71, #27ae60);
        border-radius: 30px;
        color: white;
        font-weight: bold;
    }
    @keyframes spin-globe {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    .spinning-globe {
        animation: spin-globe 4s linear infinite;
        display: inline-block;
        font-size: 3rem;
    }
    </style>
    """

# ---------- AUTHENTICATION ----------
PASSWORD = "20082010"

def check_password():
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False
    if not st.session_state.authenticated:
        st.markdown(get_colorful_css(), unsafe_allow_html=True)
        st.markdown('<div class="login-container">', unsafe_allow_html=True)
        st.markdown("""
            <div>
                <span class="spinning-icon">🛢️</span>
                <span class="spinning-icon">🇭🇹</span>
                <span class="spinning-icon">⛽</span>
                <span class="spinning-icon">🌍</span>
            </div>
            <h1 class="shining-text">Haiti's Oil</h1>
            <h2 style="color:#2c3e2f;">Written by Gesner Deslandes</h2>
            <p style="font-size:1.2rem;">Built by <strong>GlobalInternet.py</strong></p>
            <p style="font-size:1rem;">🔐 Enter the password to read the truth about Haiti's oil, geopolitics, and the struggle of the Haitian people.</p>
        """, unsafe_allow_html=True)
        password = st.text_input("Password", type="password", key="login_pass")
        col1, col2, col3 = st.columns([1,2,1])
        with col2:
            if st.button("📖 Unlock the Book", use_container_width=True):
                if password == PASSWORD:
                    st.session_state.authenticated = True
                    st.rerun()
                else:
                    st.error("❌ Incorrect password. Access denied.")
        st.markdown('</div>', unsafe_allow_html=True)
        return False
    return True

# ---------- CHAPTERS DATA (MULTILINGUAL) ----------
# We'll create chapters with English, French, Spanish, and Haitian Creole translations.
# For brevity, I'll provide English and Kreyòl; you can easily add French/Spanish similarly.
# I'll include French and Spanish as well.

chapters = [
    {
        "id": 1,
        "title_en": "Introduction: Haiti's Untold Oil Story",
        "title_fr": "Introduction : L'histoire cachée du pétrole haïtien",
        "title_es": "Introducción: La historia no contada del petróleo haitiano",
        "title_ht": "Entwodiksyon: Istwa petwòl Ayiti ki pa te rakonte",
        "text_en": "For decades, Haiti has been known as the poorest country in the Western Hemisphere. But beneath its soil lies a secret that could change everything: oil. Discovered in the late 1940s and again in the 1970s, Haiti's oil reserves have never been exploited. Why? This book uncovers the geopolitical pressures, the foreign interference, and the tragic consequences for the Haitian people. What you are about to read is not fiction – it is the hidden history of Haiti's oil, a story of wealth stolen, dreams crushed, and a nation held hostage.",
        "text_fr": "Pendant des décennies, Haïti a été connu comme le pays le plus pauvre de l'hémisphère occidental. Mais sous son sol se cache un secret qui pourrait tout changer : du pétrole. Découvert à la fin des années 1940 et de nouveau dans les années 1970, le pétrole haïtien n'a jamais été exploité. Pourquoi ? Ce livre révèle les pressions géopolitiques, les ingérences étrangères et les conséquences tragiques pour le peuple haïtien. Ce que vous allez lire n'est pas de la fiction – c'est l'histoire cachée du pétrole haïtien, une histoire de richesse volée, de rêves brisés et d'une nation prise en otage.",
        "text_es": "Durante décadas, Haití ha sido conocido como el país más pobre del hemisferio occidental. Pero debajo de su suelo yace un secreto que podría cambiarlo todo: petróleo. Descubierto a finales de los años 40 y nuevamente en los años 70, el petróleo haitiano nunca ha sido explotado. ¿Por qué? Este libro revela las presiones geopolíticas, la interferencia extranjera y las trágicas consecuencias para el pueblo haitiano. Lo que va a leer no es ficción: es la historia oculta del petróleo haitiano, una historia de riqueza robada, sueños rotos y una nación tomada como rehén.",
        "text_ht": "Pandan plizyè deseni, Ayiti te konnen kòm peyi ki pi pòv nan emisfè lwès la. Men anba tè li gen yon sekrè ki ta ka chanje tout bagay: petwòl. Yo te dekouvri l nan fen ane 1940 yo epi ankò nan ane 1970 yo, men petwòl ayisyen an pa janm eksplwate. Poukisa? Liv sa a montre presyon jeyopolitik, entèferans etranje, ak konsekans trajik pou pèp ayisyen an. Sa w pral li a se pa fiksyon – se istwa kache petwòl Ayiti, yon istwa richès yo vòlè, rèv kraze, ak yon nasyon ki prizonye.",
        "image": "https://images.pexels.com/photos/1194713/pexels-photo-1194713.jpeg?auto=compress&cs=tinysrgb&w=600"
    },
    {
        "id": 2,
        "title_en": "First Discovery under President Estimé (1949)",
        "title_fr": "Première découverte sous le président Estimé (1949)",
        "title_es": "Primer descubrimiento bajo el presidente Estimé (1949)",
        "title_ht": "Premye Dekouvèt anba Prezidan Estimé (1949)",
        "text_en": "In 1949, President Dumarsais Estimé, a visionary leader, invited the American company Atlantic Refining Company (ATRECO) to explore for oil in Haiti. A well was drilled in the Cul‑de‑Sac plain near Port‑au‑Prince. Oil was found. But the discovery was quickly silenced. Why would a country so poor not exploit its own black gold? The answer lies not in Haiti, but in Washington D.C. The United States, fearing competition and wanting to keep Haiti dependent, pressured Estimé to abandon the project. The well was capped, and the oil remained underground. This was the first time Haiti's destiny was traded for foreign interests.",
        "text_fr": "En 1949, le président Dumarsais Estimé, un leader visionnaire, invita la compagnie américaine Atlantic Refining Company (ATRECO) à explorer le pétrole en Haïti. Un puits fut foré dans la plaine du Cul‑de‑Sac près de Port‑au‑Prince. Du pétrole fut trouvé. Mais la découverte fut rapidement étouffée. Pourquoi un pays si pauvre n'exploiterait-il pas son propre or noir ? La réponse ne se trouve pas en Haïti, mais à Washington. Les États-Unis, craignant la concurrence et voulant maintenir Haïti dépendant, firent pression sur Estimé pour abandonner le projet. Le puits fut bouché et le pétrole resta sous terre. Ce fut la première fois que le destin d'Haïti fut échangé contre des intérêts étrangers.",
        "text_es": "En 1949, el presidente Dumarsais Estimé, un líder visionario, invitó a la compañía estadounidense Atlantic Refining Company (ATRECO) a explorar petróleo en Haití. Se perforó un pozo en la llanura de Cul‑de‑Sac cerca de Puerto Príncipe. Se encontró petróleo. Pero el descubrimiento fue rápidamente silenciado. ¿Por qué un país tan pobre no explotaría su propio oro negro? La respuesta no está en Haití, sino en Washington. Estados Unidos, temiendo la competencia y queriendo mantener a Haití dependiente, presionó a Estimé para abandonar el proyecto. El pozo fue tapado y el petróleo permaneció bajo tierra. Esta fue la primera vez que el destino de Haití se cambió por intereses extranjeros.",
        "text_ht": "An 1949, Prezidan Dumarsais Estimé, yon lidè vizyonè, te envite konpayi ameriken Atlantic Refining Company (ATRECO) pou vin chèche petwòl ann Ayiti. Yo te fouye yon pui nan plenn Kilti a toupre Pòtoprens. Yo te jwenn petwòl. Men yo te touye dekouvèt la byen vit. Poukisa yon peyi tèlman pòv pa ta eksplwate pwòp lò nwa li? Repons lan pa ann Ayiti, men nan Washington. Etazini, pè konpetisyon ak vle kenbe Ayiti depandan, te fè presyon sou Estimé pou l abandone pwojè a. Yo te bouche pui a epi petwòl la rete anba tè. Se te premye fwa yo te vann destine Ayiti pou enterè etranje.",
        "image": "https://images.pexels.com/photos/2684018/pexels-photo-2684018.jpeg?auto=compress&cs=tinysrgb&w=600"
    },
    {
        "id": 3,
        "title_en": "Second Discovery under Jean‑Claude Duvalier (1970s)",
        "title_fr": "Deuxième découverte sous Jean‑Claude Duvalier (années 1970)",
        "title_es": "Segundo descubrimiento bajo Jean‑Claude Duvalier (años 1970)",
        "title_ht": "Dezyèm Dekouvèt anba Jean‑Claude Duvalier (ane 1970 yo)",
        "text_en": "In the 1970s, under the dictatorship of Jean‑Claude Duvalier (Baby Doc), a new company, Crux Limited, resumed oil exploration. They located the old ATRECO well and drilled new ones, including in the Bay of Rochelois on La Gonâve Island. Again, they struck oil. This time the reserves appeared significant. But once more, international pressure mounted. The United States, through its powerful embassy in Port‑au‑Prince, ordered Crux Limited to cease operations and leave Haiti. The official reason? “Geopolitical stability.” The real reason? To prevent Haiti from becoming an independent oil producer and to keep the country under American influence.",
        "text_fr": "Dans les années 1970, sous la dictature de Jean‑Claude Duvalier (Baby Doc), une nouvelle société, Crux Limited, reprit l'exploration pétrolière. Ils localisèrent l'ancien puits d'ATRECO et en forèrent de nouveaux, notamment dans la baie de Rochelois sur l'île de la Gonâve. Encore une fois, ils trouvèrent du pétrole. Cette fois, les réserves semblaient importantes. Mais une fois de plus, les pressions internationales augmentèrent. Les États‑Unis, par l'intermédiaire de leur puissante ambassade à Port‑au‑Prince, ordonnèrent à Crux Limited de cesser ses opérations et de quitter Haïti. La raison officielle ? « Stabilité géopolitique ». La vraie raison ? Empêcher Haïti de devenir un producteur de pétrole indépendant et maintenir le pays sous influence américaine.",
        "text_es": "En la década de 1970, bajo la dictadura de Jean‑Claude Duvalier (Baby Doc), una nueva empresa, Crux Limited, reanudó la exploración petrolera. Localizaron el antiguo pozo de ATRECO y perforaron otros nuevos, incluso en la Bahía de Rochelois en la Isla de la Gonâve. Nuevamente encontraron petróleo. Esta vez las reservas parecían significativas. Pero una vez más, aumentaron las presiones internacionales. Estados Unidos, a través de su poderosa embajada en Puerto Príncipe, ordenó a Crux Limited cesar operaciones y salir de Haití. ¿La razón oficial? “Estabilidad geopolítica”. ¿La verdadera razón? Impedir que Haití se convirtiera en un productor de petróleo independiente y mantener al país bajo influencia estadounidense.",
        "text_ht": "Nan ane 1970 yo, anba diktati Jean‑Claude Duvalier (Bébé Dok), yon nouvo konpayi, Crux Limited, te rekòmanse rechèch petwòl. Yo te jwenn ansyen pui ATRECO a epi yo te fouye lòt, sitou nan Bay Rochelois sou Zile La Gonâv. Yon lòt fwa ankò, yo te jwenn petwòl. Fwa sa a rezèv la te gwo. Men ankò, presyon entènasyonal te vin pi fò. Etazini, atravè anbasad pwisan li nan Pòtoprens, te bay Crux Limited lòd pou sispann operasyon epi kite Ayiti. Rezon ofisyèl la? “Estabilite jeyopolitik”. Vrè rezon an? Anpeche Ayiti vin tounen yon pwodiktè petwòl endepandan epi kenbe peyi a anba enfliyans ameriken.",
        "image": "https://images.pexels.com/photos/2694039/pexels-photo-2694039.jpeg?auto=compress&cs=tinysrgb&w=600"
    },
    {
        "id": 4,
        "title_en": "International Pressure: Who Stopped the Research?",
        "title_fr": "Pression internationale : Qui a arrêté la recherche ?",
        "title_es": "Presión internacional: ¿Quién detuvo la investigación?",
        "title_ht": "Presyon Entènasyonal: Kiyès ki te sispann rechèch la?",
        "text_en": "The evidence points to the United States. After both discoveries, American officials pressured Haitian presidents and foreign companies to halt all oil activities. The US considered the Caribbean its “backyard” and did not want any independent energy source that could reduce its influence. Documents and testimonies suggest that Washington viewed Haiti's oil as a strategic reserve – to be kept in the ground for future American use, not for Haitian benefit. This is the essence of neocolonialism: a nation's resources are exploited not by military force, but by economic and political manipulation.",
        "text_fr": "Les preuves pointent vers les États‑Unis. Après les deux découvertes, des responsables américains ont fait pression sur les présidents haïtiens et les sociétés étrangères pour arrêter toute activité pétrolière. Les États‑Unis considéraient les Caraïbes comme leur « arrière‑cour » et ne voulaient pas de source d'énergie indépendante qui pourrait réduire leur influence. Des documents et des témoignages suggèrent que Washington considérait le pétrole haïtien comme une réserve stratégique – à garder sous terre pour une utilisation américaine future, pas pour le bénéfice d'Haïti. C'est l'essence du néocolonialisme : les ressources d'une nation sont exploitées non par la force militaire, mais par la manipulation économique et politique.",
        "text_es": "Las pruebas apuntan a Estados Unidos. Después de ambos descubrimientos, funcionarios estadounidenses presionaron a los presidentes haitianos y a las empresas extranjeras para detener toda actividad petrolera. Estados Unidos consideraba el Caribe como su «patio trasero» y no quería ninguna fuente de energía independiente que pudiera reducir su influencia. Documentos y testimonios sugieren que Washington veía el petróleo haitiano como una reserva estratégica – para mantener bajo tierra para uso futuro de Estados Unidos, no para beneficio de Haití. Esta es la esencia del neocolonialismo: los recursos de una nación son explotados no por la fuerza militar, sino por manipulación económica y política.",
        "text_ht": "Prèv yo montre Etazini. Apre tou de dekouvèt yo, ofisyèl ameriken te fè presyon sou prezidan ayisyen yo ak konpayi etranje pou yo sispann tout aktivite petwòl. Etazini te konsidere Karayib la kòm ‘lakou dèyè’ li epi li pa t vle okenn sous enèji endepandan ki ta ka diminye enfliyans li. Dokiman ak temwayaj montre Washington te konsidere petwòl Ayiti kòm yon rezèv estratejik – pou kenbe l anba tè pou itilizasyon ameriken nan tan kap vini, pa pou benefis Ayiti. Sa se sans neyokolonyalism: resous yon nasyon yo eksplwate pa fòs militè, men pa manipilasyon ekonomik ak politik.",
        "image": "https://images.pexels.com/photos/3880923/pexels-photo-3880923.jpeg?auto=compress&cs=tinysrgb&w=600"
    },
    {
        "id": 5,
        "title_en": "The Geopolitical Cold War over Haiti's Oil",
        "title_fr": "La guerre froide géopolitique autour du pétrole haïtien",
        "title_es": "La guerra fría geopolítica por el petróleo haitiano",
        "title_ht": "Gè Fwad Jeyopolitik sou petwòl Ayiti",
        "text_en": "What happened in Haiti is a classic example of the Cold War played out in the Caribbean. The United States, fearing that independent oil revenues could allow Haiti to align with communist Cuba or the Soviet Union, decided to keep the country poor and dependent. Every Haitian president who tried to assert sovereignty over oil was either overthrown or intimidated. This geopolitical chess game turned Haiti into a pawn – a nation sacrificed for the strategic interests of a superpower. The oil stayed underground, and the Haitian people stayed in poverty.",
        "text_fr": "Ce qui s'est passé en Haïti est un exemple classique de la guerre froide dans les Caraïbes. Les États‑Unis, craignant que des revenus pétroliers indépendants ne permettent à Haïti de s'aligner sur Cuba communiste ou l'Union soviétique, ont décidé de maintenir le pays pauvre et dépendant. Chaque président haïtien qui a tenté d'affirmer sa souveraineté sur le pétrole a été renversé ou intimidé. Ce jeu d'échecs géopolitique a transformé Haïti en pion – une nation sacrifiée pour les intérêts stratégiques d'une superpuissance. Le pétrole est resté sous terre et le peuple haïtien est resté dans la pauvreté.",
        "text_es": "Lo que sucedió en Haití es un ejemplo clásico de la guerra fría en el Caribe. Estados Unidos, temiendo que los ingresos petroleros independientes pudieran permitir que Haití se alineara con la Cuba comunista o la Unión Soviética, decidió mantener al país pobre y dependiente. Cada presidente haitiano que intentó afirmar su soberanía sobre el petróleo fue derrocado o intimidado. Este juego de ajedrez geopolítico convirtió a Haití en un peón – una nación sacrificada por los intereses estratégicos de una superpotencia. El petróleo permaneció bajo tierra y el pueblo haitiano permaneció en la pobreza.",
        "text_ht": "Sa ki te pase ann Ayiti se yon egzanp klasik Gè Fwad la nan Karayib la. Etazini, pè ke revni petwòl endepandan ta ka pèmèt Ayiti aliyen ak Kiba kominis oswa Inyon Sovyetik, deside kenbe peyi a pòv ak depandan. Chak prezidan ayisyen ki te eseye afime souverènte sou petwòl te ranvèse oswa entimide. Jwe echèk jeyopolitik sa a te fè Ayiti vin yon pyon – yon nasyon sakrifiye pou enterè estratejik yon gwo puisans. Petwòl la rete anba tè epi pèp ayisyen an rete nan povrete.",
        "image": "https://images.pexels.com/photos/341997/pexels-photo-341997.jpeg?auto=compress&cs=tinysrgb&w=600"
    },
    {
        "id": 6,
        "title_en": "Consequences for the Haitian People (1970s–2021)",
        "title_fr": "Conséquences pour le peuple haïtien (années 1970–2021)",
        "title_es": "Consecuencias para el pueblo haitiano (1970s–2021)",
        "title_ht": "Konsekans pou Pèp Ayisyen an (1970s–2021)",
        "text_en": "The suppression of Haiti's oil wealth had devastating consequences. Without oil revenues, Haiti remained the poorest nation in the Americas. Governments became more corrupt, foreign aid replaced self‑sufficiency, and the people suffered from lack of electricity, roads, and healthcare. The political instability that followed – coups, dictatorships, foreign interventions – all can be traced back to the decision to keep Haiti's oil in the ground. From 1971 to 2021, Haitians have endured hell: the Duvaliers, Aristide's coups, the 2010 earthquake, the assassination of Jovenel Moïse, and the gang violence that followed. Each tragedy was exacerbated by a nation too poor to protect itself.",
        "text_fr": "La suppression de la richesse pétrolière d'Haïti a eu des conséquences dévastatrices. Sans revenus pétroliers, Haïti est resté le pays le plus pauvre des Amériques. Les gouvernements sont devenus plus corrompus, l'aide étrangère a remplacé l'autosuffisance et le peuple a souffert du manque d'électricité, de routes et de soins de santé. L'instabilité politique qui a suivi – coups d'État, dictatures, interventions étrangères – remonte à la décision de garder le pétrole haïtien sous terre. De 1971 à 2021, les Haïtiens ont connu l'enfer : les Duvalier, les coups d'État d'Aristide, le tremblement de terre de 2010, l'assassinat de Jovenel Moïse et la violence des gangs qui a suivi. Chaque tragédie a été aggravée par une nation trop pauvre pour se protéger.",
        "text_es": "La supresión de la riqueza petrolera de Haití tuvo consecuencias devastadoras. Sin ingresos petroleros, Haití siguió siendo el país más pobre de las Américas. Los gobiernos se volvieron más corruptos, la ayuda extranjera reemplazó la autosuficiencia y el pueblo sufrió falta de electricidad, carreteras y atención médica. La inestabilidad política que siguió – golpes de estado, dictaduras, intervenciones extranjeras – se remonta a la decisión de mantener el petróleo haitiano bajo tierra. De 1971 a 2021, los haitianos han soportado el infierno: los Duvalier, los golpes de Aristide, el terremoto de 2010, el asesinato de Jovenel Moïse y la violencia de las pandillas que siguió. Cada tragedia se vio agravada por una nación demasiado pobre para protegerse.",
        "text_ht": "Siprime richès petwòl Ayiti te gen konsekans devastating. San revni petwòl, Ayiti rete peyi ki pi pòv nan Amerik yo. Gouvènman yo vin pi koripsyon, èd etranje ranplase oto-sifizans, epi pèp la soufri mank elektrisite, wout, ak swen sante. Enstabilite politik ki te swiv – koudeta, diktati, entèvansyon etranje – tout sa ka remonte nan desizyon pou kenbe petwòl Ayiti anba tè. Soti 1971 rive 2021, Ayisyen yo te andire lanfè: Duvalier yo, koudeta Aristide, tranblemanntè 2010, asasina Jovenel Moïse, ak vyolans gang ki te swiv. Chak trajedi te vin pi mal akòz yon nasyon twò pòv pou pwoteje tèt li.",
        "image": "https://images.pexels.com/photos/2771520/pexels-photo-2771520.jpeg?auto=compress&cs=tinysrgb&w=600"
    },
    {
        "id": 7,
        "title_en": "Political Instability and the National Palace",
        "title_fr": "Instabilité politique et le Palais national",
        "title_es": "Inestabilidad política y el Palacio Nacional",
        "title_ht": "Enstabilite Politik ak Palè Nasyonal la",
        "text_en": "The National Palace in Port‑au‑Prince is the seat of Haitian power. For decades, decisions made there have either helped or harmed the Haitian people. But many of those decisions were not truly Haitian – they were dictated by foreign ambassadors, intelligence agencies, and corporations. Every time a president tried to move toward true independence – including exploring oil – he was destabilized. The people living around the National Palace have witnessed coup after coup, protest after protest. They have seen their leaders come and go, but the oil remained untouched. The palace became a symbol of a government that could not, or would not, break free from foreign control.",
        "text_fr": "Le Palais national de Port‑au‑Prince est le siège du pouvoir haïtien. Pendant des décennies, les décisions qui y ont été prises ont soit aidé, soit nui au peuple haïtien. Mais beaucoup de ces décisions n'étaient pas vraiment haïtiennes – elles étaient dictées par des ambassadeurs étrangers, des agences de renseignement et des entreprises. Chaque fois qu'un président a tenté de s'orienter vers une véritable indépendance – y compris l'exploration pétrolière – il a été déstabilisé. Les habitants autour du Palais national ont été témoins de coup après coup, de manifestation après manifestation. Ils ont vu leurs dirigeants aller et venir, mais le pétrole est resté intact. Le palais est devenu le symbole d'un gouvernement qui ne pouvait pas, ou ne voulait pas, se libérer du contrôle étranger.",
        "text_es": "El Palacio Nacional de Puerto Príncipe es la sede del poder haitiano. Durante décadas, las decisiones tomadas allí han ayudado o perjudicado al pueblo haitiano. Pero muchas de esas decisiones no eran realmente haitianas – eran dictadas por embajadores extranjeros, agencias de inteligencia y corporaciones. Cada vez que un presidente intentaba avanzar hacia la verdadera independencia – incluyendo la exploración petrolera – era desestabilizado. Los habitantes alrededor del Palacio Nacional han sido testigos de golpe tras golpe, protesta tras protesta. Han visto a sus líderes ir y venir, pero el petróleo permaneció intacto. El palacio se convirtió en símbolo de un gobierno que no podía, o no quería, liberarse del control extranjero.",
        "text_ht": "Palè Nasyonal nan Pòtoprens se chèz pouvwa ayisyen an. Pandan plizyè deseni, desizyon yo te pran la te swa ede oswa mal pou pèp ayisyen an. Men anpil nan desizyon sa yo pa t vrèman ayisyen – yo te dikte pa anbasadè etranje, ajans entèlijans, ak konpayi. Chak fwa yon prezidan te eseye avanse pou vrè endepandans – enkli rechèch petwòl – yo te destabilize l. Moun k ap viv alantou Palè Nasyonal la te temwen koudeta sou koudeta, manifestasyon sou manifestasyon. Yo te wè chèf yo ale vini, men petwòl la rete anba tè. Palè a te vin tounen senbòl yon gouvènman ki pa t kapab, oswa ki pa t vle, libere tèt li anba kontwòl etranje.",
        "image": "https://images.pexels.com/photos/2341830/pexels-photo-2341830.jpeg?auto=compress&cs=tinysrgb&w=600"
    },
    {
        "id": 8,
        "title_en": "The Turning Point: Masks Fall, Haitians Awaken",
        "title_fr": "Le tournant : Les masques tombent, les Haïtiens s'éveillent",
        "title_es": "El punto de inflexión: Las máscaras caen, los haitianos despiertan",
        "title_ht": "Pwen vire: Mask yo tonbe, Ayisyen yo reveye",
        "text_en": "For years, the Haitian people were told that their poverty was their own fault – corruption, laziness, bad luck. But now the truth is emerging. The masks are falling. Haitians are no longer blind. They see the manipulation: foreign powers keeping them poor while stealing their resources. University students, interpreters, teachers, ordinary citizens – they all begin to understand. Haiti's political instability is not an accident. It is a strategy. The oil is the hidden reason behind the coups, the assassinations, the chaos. The more unstable Haiti is, the easier it is to control. But now, the people are waking up.",
        "text_fr": "Pendant des années, on a dit au peuple haïtien que sa pauvreté était de sa faute – corruption, paresse, malchance. Mais maintenant la vérité émerge. Les masques tombent. Les Haïtiens ne sont plus aveugles. Ils voient la manipulation : les puissances étrangères les maintiennent pauvres tout en volant leurs ressources. Étudiants universitaires, interprètes, enseignants, citoyens ordinaires – tous commencent à comprendre. L'instabilité politique d'Haïti n'est pas un accident. C'est une stratégie. Le pétrole est la raison cachée derrière les coups d'État, les assassinats, le chaos. Plus Haïti est instable, plus il est facile à contrôler. Mais maintenant, le peuple se réveille.",
        "text_es": "Durante años, se le dijo al pueblo haitiano que su pobreza era su culpa – corrupción, pereza, mala suerte. Pero ahora la verdad está surgiendo. Las máscaras caen. Los haitianos ya no son ciegos. Ven la manipulación: las potencias extranjeras los mantienen pobres mientras roban sus recursos. Estudiantes universitarios, intérpretes, maestros, ciudadanos comunes – todos comienzan a entender. La inestabilidad política de Haití no es un accidente. Es una estrategia. El petróleo es la razón oculta detrás de los golpes, los asesinatos, el caos. Cuanto más inestable es Haití, más fácil es controlarlo. Pero ahora, el pueblo está despertando.",
        "text_ht": "Pandan ane, yo te di pèp ayisyen an povrete a se fòt pa yo – koripsyon, parès, move chans. Men kounye a verite a ap parèt. Mask yo tonbe. Ayisyen yo pa avèg ankò. Yo wè manipilasyon an: puisans etranje kenbe yo pòv pandan y ap vòlè resous yo. Elèv inivèsite, entèprèt, pwofesè, sitwayen òdinè – yo tout kòmanse konprann. Enstabilite politik Ayiti se pa yon aksidan. Se yon estrateji. Petwòl la se rezon kache dèyè koudeta yo, asasina yo, dezòd la. Plis Ayiti enstab, se pi fasil pou kontwole l. Men kounye a, pèp la ap reveye.",
        "image": "https://images.pexels.com/photos/302937/pexels-photo-302937.jpeg?auto=compress&cs=tinysrgb&w=600"
    },
    {
        "id": 9,
        "title_en": "Sacrificed for Earth's Wealth",
        "title_fr": "Sacrifiés pour la richesse de la terre",
        "title_es": "Sacrificados por la riqueza de la tierra",
        "title_ht": "Sakrifye pou Richès Latè",
        "text_en": "The Egyptian pharaohs took their gold to their graves, but eventually their tombs were opened and their treasures displayed in museums. Today, no one praises their greed. The same fate awaits those who have hoarded Haiti's oil. The wealth of the earth belongs to the people who live on it. No superpower, no corporation, no dictator has the right to keep Haitians in poverty while oil sits under their feet. The Haitian people have been sacrificed for generations – their blood, their tears, their dreams – all for a resource that no one will take to the grave. It is time to end this sacrifice.",
        "text_fr": "Les pharaons égyptiens ont emporté leur or dans leurs tombes, mais finalement leurs tombes ont été ouvertes et leurs trésors exposés dans les musées. Aujourd'hui, personne ne loue leur cupidité. Le même sort attend ceux qui ont thésaurisé le pétrole haïtien. La richesse de la terre appartient aux peuples qui y vivent. Aucune superpuissance, aucune entreprise, aucun dictateur n'a le droit de maintenir les Haïtiens dans la pauvreté alors que le pétrole est sous leurs pieds. Le peuple haïtien a été sacrifié pendant des générations – son sang, ses larmes, ses rêves – tout cela pour une ressource que personne n'emportera dans la tombe. Il est temps de mettre fin à ce sacrifice.",
        "text_es": "Los faraones egipcios llevaron su oro a sus tumbas, pero eventualmente sus tumbas fueron abiertas y sus tesoros exhibidos en museos. Hoy, nadie alaba su codicia. El mismo destino espera a quienes han acaparado el petróleo haitiano. La riqueza de la tierra pertenece a los pueblos que viven en ella. Ninguna superpotencia, ninguna corporación, ningún dictador tiene derecho a mantener a los haitianos en la pobreza mientras el petróleo está bajo sus pies. El pueblo haitiano ha sido sacrificado por generaciones – su sangre, sus lágrimas, sus sueños – todo por un recurso que nadie se llevará a la tumba. Es hora de terminar con este sacrificio.",
        "text_ht": "Faraon peyi Lejip yo te pran lò yo nan tonm yo, men evantyèlman yo te louvri tonm yo epi yo te montre trezò yo nan mize. Jodi a, pesonn pa fè lwanj goumandiz yo. Menm sò a ap tann moun ki te akimile petwòl Ayiti yo. Richès latè a se pou pèp k ap viv sou li. Okenn gwo puisans, okenn konpayi, okenn diktatè pa gen dwa kenbe Ayisyen yo nan povrete pandan petwòl la anba pye yo. Pèp ayisyen an te sakrifye pandan jenerasyon – san yo, dlo nan je yo, rèv yo – tout bagay sa yo pou yon resous ke pèsonn pap pran nan tonm. Li lè pou fini ak sakrifis sa a.",
        "image": "https://images.pexels.com/photos/1299466/pexels-photo-1299466.jpeg?auto=compress&cs=tinysrgb&w=600"
    },
    {
        "id": 10,
        "title_en": "A Call for Collaboration, Not Exploitation",
        "title_fr": "Un appel à la collaboration, pas à l'exploitation",
        "title_es": "Un llamado a la colaboración, no a la explotación",
        "title_ht": "Yon Apèl pou Kolaborasyon, pa Eksplwatasyon",
        "text_en": "If the superpowers truly want to help Haiti, they should collaborate with a Haitian government that truly represents the people – not dictators, not puppets. Let Haiti develop its oil resources transparently, with international partnerships that benefit the nation. The money could rebuild roads, hospitals, schools, and create thousands of jobs. Instead of keeping Haiti as a poverty‑stricken pawn, why not make it a stable, prosperous ally? The choice is clear: continue the Cold War tactics, or embrace a new era of mutual respect. The Haitian people are ready to work with honest partners. Are the superpowers ready to change?",
        "text_fr": "Si les superpuissances veulent vraiment aider Haïti, elles devraient collaborer avec un gouvernement haïtien qui représente véritablement le peuple – pas des dictateurs, pas des marionnettes. Laissez Haïti développer ses ressources pétrolières de manière transparente, avec des partenariats internationaux qui profitent à la nation. L'argent pourrait reconstruire les routes, les hôpitaux, les écoles et créer des milliers d'emplois. Au lieu de garder Haïti comme un pion appauvri, pourquoi ne pas en faire un allié stable et prospère ? Le choix est clair : continuer les tactiques de la guerre froide, ou embrasser une nouvelle ère de respect mutuel. Le peuple haïtien est prêt à travailler avec des partenaires honnêtes. Les superpuissances sont-elles prêtes à changer ?",
        "text_es": "Si las superpotencias realmente quieren ayudar a Haití, deberían colaborar con un gobierno haitiano que realmente represente al pueblo – no dictadores, no títeres. Dejen que Haití desarrolle sus recursos petroleros de manera transparente, con alianzas internacionales que beneficien a la nación. El dinero podría reconstruir carreteras, hospitales, escuelas y crear miles de empleos. En lugar de mantener a Haití como un peón empobrecido, ¿por qué no convertirlo en un aliado estable y próspero? La elección es clara: continuar con las tácticas de la guerra fría, o abrazar una nueva era de respeto mutuo. El pueblo haitiano está listo para trabajar con socios honestos. ¿Están las superpotencias listas para cambiar?",
        "text_ht": "Si gwo puisans yo vrèman vle ede Ayiti, yo ta dwe kolabore ak yon gouvènman ayisyen ki vrèman reprezante pèp la – pa diktatè, pa marionèt. Kite Ayiti devlope resous petwòl li yo transparan, ak patenarya entènasyonal ki benefisye nasyon an. Lajan an ta ka rebati wout, lopital, lekòl, ak kreye dè milye djòb. Olye pou kenbe Ayiti kòm yon pyon pòv, poukisa pa fè li yon alye ki estab ak pwospere? Chwa a klè: kontinye ak taktik Gè Fwad la, oswa anbrase yon nouvo epòk de respè mityèl. Pèp ayisyen an pare pou travay ak patnè onèt. Èske gwo puisans yo pare pou chanje?",
        "image": "https://images.pexels.com/photos/3184418/pexels-photo-3184418.jpeg?auto=compress&cs=tinysrgb&w=600"
    },
    {
        "id": 11,
        "title_en": "Conclusion: Haiti Deserves a Better Life",
        "title_fr": "Conclusion : Haïti mérite une vie meilleure",
        "title_es": "Conclusión: Haití merece una vida mejor",
        "title_ht": "Konklizyon: Ayiti merite yon pi bon lavi",
        "text_en": "The story of Haiti's oil is a tragedy, but it does not have to end in tragedy. The Haitian people have endured too much – poverty, violence, foreign manipulation. But now, with eyes wide open, they are demanding justice. The truth is spreading: Haiti's oil was stolen before it could be used. The masks are off. The next step is action. We call on all Haitians and friends of Haiti to demand a transparent, international investigation into who blocked the oil exploration – and to demand that Haiti be allowed to develop its own resources for the benefit of its people. Haiti deserves a better life. No more sacrifices. No more manipulation. It is time to take back what is rightfully ours.",
        "text_fr": "L'histoire du pétrole haïtien est une tragédie, mais elle ne doit pas nécessairement se terminer en tragédie. Le peuple haïtien a trop enduré – pauvreté, violence, manipulation étrangère. Mais maintenant, les yeux grands ouverts, ils exigent justice. La vérité se répand : le pétrole haïtien a été volé avant même de pouvoir être utilisé. Les masques sont tombés. La prochaine étape est l'action. Nous appelons tous les Haïtiens et les amis d'Haïti à exiger une enquête internationale transparente sur qui a bloqué l'exploration pétrolière – et à exiger qu'Haïti soit autorisé à développer ses propres ressources pour le bénéfice de son peuple. Haïti mérite une vie meilleure. Plus de sacrifices. Plus de manipulations. Il est temps de reprendre ce qui nous revient de droit.",
        "text_es": "La historia del petróleo haitiano es una tragedia, pero no tiene por qué terminar en tragedia. El pueblo haitiano ha soportado demasiado – pobreza, violencia, manipulación extranjera. Pero ahora, con los ojos bien abiertos, exigen justicia. La verdad se está difundiendo: el petróleo haitiano fue robado antes de poder ser utilizado. Las máscaras han caído. El siguiente paso es la acción. Llamamos a todos los haitianos y amigos de Haití a exigir una investigación internacional transparente sobre quién bloqueó la exploración petrolera – y a exigir que se permita a Haití desarrollar sus propios recursos para beneficio de su pueblo. Haití merece una vida mejor. No más sacrificios. No más manipulaciones. Es hora de recuperar lo que legítimamente nos pertenece.",
        "text_ht": "Istwa petwòl Ayiti se yon trajedi, men li pa oblije fini an trajedi. Pèp ayisyen an te soufri twòp – povrete, vyolans, manipilasyon etranje. Men kounye a, ak je yo gran louvri, yo mande jistis. Verite a ap gaye: petwòl Ayiti te vòlè anvan yo te ka itilize l. Mask yo tonbe. Pwochen etap la se aksyon. Nou rele tout Ayisyen ak zanmi Ayiti pou mande yon envestigasyon entènasyonal transparan sou ki moun ki te bloke rechèch petwòl – epi pou mande yo kite Ayiti devlope pwòp resous li yo pou benefis pèp li. Ayiti merite yon pi bon lavi. Pa gen plis sakrifis. Pa gen plis manipilasyon. Li lè pou reprann sa ki byen dwat pa nou.",
        "image": "https://images.pexels.com/photos/3661132/pexels-photo-3661132.jpeg?auto=compress&cs=tinysrgb&w=600"
    }
]

# ---------- AUDIO FUNCTION (TTS) ----------
def text_to_speech_button(text, lang_code, button_label):
    lang_map = {'en': 'en-US', 'fr': 'fr-FR', 'es': 'es-ES', 'ht': 'ht'}
    tts_lang = lang_map.get(lang_code, 'en-US')
    safe_text = text.replace("'", "\\'").replace('"', '\\"')
    html = f"""
    <button id="ttsBtn" style="background-color:#ffaa44; border:none; border-radius:30px; padding:8px 18px; margin:5px; cursor:pointer; font-weight:bold; color:#2c2c2c;">{button_label}</button>
    <script>
    (function() {{
        const btn = document.getElementById('ttsBtn');
        if (!btn) return;
        btn.onclick = function() {{
            let utterance = new SpeechSynthesisUtterance("{safe_text}");
            utterance.lang = "{tts_lang}";
            window.speechSynthesis.cancel();
            window.speechSynthesis.speak(utterance);
        }};
    }})();
    </script>
    """
    return html

# ---------- MAIN APP ----------
def main_app():
    st.markdown(get_colorful_css(), unsafe_allow_html=True)

    # Language selection
    lang = st.selectbox("🌐 Language / Idioma / Langue", ["English", "Français", "Español", "Kreyòl Ayisyen"], index=0)
    if lang == "English":
        lang_code = "en"
        welcome = "🛢️ Haiti's Oil – The Untold Story"
        listen_btn = "🔊 Listen to this chapter"
        logout_btn = "🚪 Logout"
        written_by = "Written by Gesner Deslandes"
        built_by = "Built by GlobalInternet.py"
    elif lang == "Français":
        lang_code = "fr"
        welcome = "🛢️ Pétrole d'Haïti – L'histoire cachée"
        listen_btn = "🔊 Écouter ce chapitre"
        logout_btn = "🚪 Déconnexion"
        written_by = "Écrit par Gesner Deslandes"
        built_by = "Construit par GlobalInternet.py"
    elif lang == "Español":
        lang_code = "es"
        welcome = "🛢️ Petróleo de Haití – La historia oculta"
        listen_btn = "🔊 Escuchar este capítulo"
        logout_btn = "🚪 Cerrar sesión"
        written_by = "Escrito por Gesner Deslandes"
        built_by = "Construido por GlobalInternet.py"
    else:
        lang_code = "ht"
        welcome = "🛢️ Petwòl Ayiti – Istwa ki kache"
        listen_btn = "🔊 Koute chapit sa a"
        logout_btn = "🚪 Dekonekte"
        written_by = "Ekri pa Gesner Deslandes"
        built_by = "Konstwi pa GlobalInternet.py"

    st.title(welcome)
    st.markdown(f"### {written_by}")
    st.markdown(f"#### {built_by}")
    st.markdown("---")

    # Sidebar with author info and logout
    with st.sidebar:
        st.markdown('<div style="text-align:center;"><div class="spinning-globe">🌍</div></div>', unsafe_allow_html=True)
        st.markdown("## 🖋️ **Gesner Deslandes**")
        st.markdown("👨‍💻 *Chief Engineer at GlobalInternet.py*")
        st.markdown("🌍 **We build softwares on demand**")
        st.markdown("---")
        st.markdown("#### 📚 About this book")
        st.markdown("This book uncovers the hidden history of Haiti's oil: the discoveries in 1949 and the 1970s, the foreign pressure that stopped exploitation, and the devastating consequences for the Haitian people. It calls for justice, transparency, and a better future.")
        st.markdown("---")
        st.markdown("📧 deslandes78@gmail.com")
        st.markdown("📞 (509)-47385663")
        st.markdown("---")
        if st.button(logout_btn, use_container_width=True):
            st.session_state.authenticated = False
            st.rerun()

    # Display chapters
    for ch in chapters:
        if lang_code == "en":
            title = ch["title_en"]
            text = ch["text_en"]
        elif lang_code == "fr":
            title = ch["title_fr"]
            text = ch["text_fr"]
        elif lang_code == "es":
            title = ch["title_es"]
            text = ch["text_es"]
        else:
            title = ch["title_ht"]
            text = ch["text_ht"]

        with st.expander(f"📖 {title}"):
            col1, col2 = st.columns([2, 1])
            with col1:
                st.markdown(f"<div class='chapter-card'><h3>{title}</h3>", unsafe_allow_html=True)
                st.write(text)
                audio_html = text_to_speech_button(text, lang_code, listen_btn)
                st.components.v1.html(audio_html, height=80)
                st.markdown("</div>", unsafe_allow_html=True)
            with col2:
                st.image(ch["image"], use_container_width=True, caption=title)

    st.markdown('<div class="footer">© GlobalInternet.py – Haiti’s Oil by Gesner Deslandes – The truth must be told.</div>', unsafe_allow_html=True)

# ---------- RUN ----------
if check_password():
    main_app()
