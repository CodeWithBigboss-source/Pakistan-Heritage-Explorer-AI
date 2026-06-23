"""
seed_data.py
------------
One-time script to populate heritage.db with the 10 historical places.

Run with:
    python seed_data.py

Safe to re-run: it clears existing rows first, so you can edit content
below and re-seed without manually deleting the DB file.
"""

import json
from app.database import SessionLocal, Base, engine
from app.models import HistoricalPlace

# Make sure tables exist before we try to insert into them
Base.metadata.create_all(bind=engine)

# NOTE on image_urls: these are placeholder filenames for now.
# Phase 3 will download real images and these paths will point to
# actual files in frontend/src/assets/images/<slug>/1.jpg etc.
# We set the expected path pattern now so Phase 3 just has to match it.

PLACES = [
    {
        "name": "Mohenjo-Daro",
        "slug": "mohenjo-daro",
        "city": "Larkana",
        "province": "Sindh",
        "description": "One of the world's earliest major cities, built around 2500 BCE by the Indus Valley Civilization.",
        "history": (
            "Mohenjo-Daro, meaning 'Mound of the Dead' in Sindhi, is one of the largest and best-preserved "
            "cities of the Indus Valley Civilization, flourishing around 2500 BCE. Discovered in 1922 by "
            "archaeologist R.D. Banerji, it revealed a remarkably advanced urban civilization that predates "
            "many famous ancient cities. The city featured a sophisticated grid layout, advanced drainage "
            "and sewage systems, public baths, and multi-story brick houses - engineering achievements not "
            "seen in Europe for thousands of years afterward. Mohenjo-Daro had no obvious temples or palaces, "
            "suggesting a relatively egalitarian society compared to contemporary Egyptian or Mesopotamian "
            "civilizations. The Great Bath, a large public water tank, is believed to have served ritual "
            "bathing purposes. The civilization mysteriously declined around 1900 BCE, with theories ranging "
            "from climate change and river shifts to invasion, though no definitive cause has been proven. "
            "Mohenjo-Daro was designated a UNESCO World Heritage Site in 1980 and remains one of the most "
            "important archaeological sites in South Asia."
        ),
        "year_built": "c. 2500 BCE",
        "latitude": 27.3294,
        "longitude": 68.1378,
        "image_urls": ["/assets/images/mohenjo-daro/1.jpg", "/assets/images/mohenjo-daro/2.jpg", "/assets/images/mohenjo-daro/3.jpg"],
        "video_id": "4jMji4oM8GE",
        "interesting_facts": [
            "Mohenjo-Daro's drainage system was more advanced than many cities today, 4,500 years later.",
            "The city had no apparent king, palace, or temple - unusual for its time.",
            "A famous bronze statuette known as the 'Dancing Girl' was found here.",
            "The site is threatened today by rising groundwater and salinity, requiring ongoing conservation."
        ]
    },
    {
        "name": "Taxila",
        "slug": "taxila",
        "city": "Taxila",
        "province": "Punjab",
        "description": "An ancient seat of learning and a major center of Gandhara Buddhist civilization.",
        "history": (
            "Taxila (Takshashila) was one of the earliest and most renowned centers of learning in the "
            "ancient world, with roots going back to the 6th century BCE under the Achaemenid Empire. "
            "It later flourished under the Mauryan, Greco-Bactrian, and Kushan empires, becoming a major "
            "hub of Gandhara art and Buddhist scholarship. Some accounts describe Taxila as home to an "
            "early university where subjects including medicine, philosophy, and politics were taught, "
            "attracting scholars from across Asia. Alexander the Great is recorded to have passed through "
            "the region in 326 BCE. The site contains the ruins of several ancient cities (Bhir Mound, "
            "Sirkap, Sirsukh) representing successive phases of urban development, along with numerous "
            "Buddhist stupas and monasteries, most notably at Jaulian and Dharmarajika. Taxila's strategic "
            "position on trade routes between Central Asia, Persia, and South Asia made it a melting pot "
            "of cultures, visible in its distinctive Greco-Buddhist art style. The site was added to the "
            "UNESCO World Heritage List in 1980."
        ),
        "year_built": "c. 6th century BCE",
        "latitude": 33.7463,
        "longitude": 72.7869,
        "image_urls": ["/assets/images/taxila/1.jpg", "/assets/images/taxila/2.jpg", "/assets/images/taxila/3.jpg"],
        "video_id": "zvZzbi1yB7E",
        "interesting_facts": [
            "Taxila sits at the crossroads of the ancient Silk Road trade network.",
            "The Dharmarajika Stupa is believed to enshrine relics of the Buddha himself.",
            "Taxila's art style, Gandhara art, blended Greek and Buddhist influences uniquely.",
            "The region changed hands between Persian, Greek, Mauryan, and Kushan rulers over centuries."
        ]
    },
    {
        "name": "Lahore Fort",
        "slug": "lahore-fort",
        "city": "Lahore",
        "province": "Punjab",
        "description": "A grand Mughal-era citadel showcasing centuries of imperial architecture and history.",
        "history": (
            "The Lahore Fort (Shahi Qila) is a sprawling citadel located in the northern part of Lahore's "
            "Walled City. While the site has been fortified since ancient times, the structure seen today "
            "was largely rebuilt by Mughal Emperor Akbar starting in 1566 and expanded by his successors, "
            "particularly Jahangir and Shah Jahan, over the following century. The fort showcases a unique "
            "blend of architectural styles spanning different Mughal reigns, including the famous Sheesh "
            "Mahal (Palace of Mirrors), the Naulakha Pavilion, and the Alamgiri Gate built by Aurangzeb in "
            "1673, which now serves as the fort's main entrance facing the Badshahi Mosque. The fort later "
            "saw modifications under Sikh ruler Maharaja Ranjit Singh and then the British colonial "
            "administration, each leaving their own mark on the structure. Spanning roughly 20 hectares, "
            "the fort contains palaces, gardens, and administrative buildings that together tell the story "
            "of nearly five centuries of South Asian political history. It was inscribed as a UNESCO World "
            "Heritage Site in 1981, alongside Shalimar Gardens."
        ),
        "year_built": "1566 CE (rebuilt under Akbar)",
        "latitude": 31.5881,
        "longitude": 74.3157,
        "image_urls": ["/assets/images/lahore-fort/1.jpg", "/assets/images/lahore-fort/2.jpg", "/assets/images/lahore-fort/3.jpg"],
        "video_id": "G1bgctusLPY",
        "interesting_facts": [
            "The Sheesh Mahal's walls are inlaid with thousands of small mirror pieces and colored glass.",
            "The Alamgiri Gate was built large enough for royal elephants to pass through.",
            "The fort has been ruled by Mughals, Sikhs, and the British, each adding new structures.",
            "It sits directly across from Badshahi Mosque, connected by a historic public square."
        ]
    },
    {
        "name": "Badshahi Mosque",
        "slug": "badshahi-mosque",
        "city": "Lahore",
        "province": "Punjab",
        "description": "One of the largest mosques in the world, built by Mughal Emperor Aurangzeb in 1673.",
        "history": (
            "The Badshahi Mosque ('Imperial Mosque') was commissioned by Mughal Emperor Aurangzeb and "
            "completed in 1673, making it the largest mosque in the world at the time of its construction "
            "and remaining one of the largest today. Built from red sandstone with white marble inlay "
            "domes, the mosque exemplifies the grandeur of late Mughal architecture. Its courtyard can hold "
            "tens of thousands of worshippers, and the structure famously faces the Lahore Fort across a "
            "historic plaza, the two monuments forming one of the most photographed skylines in Pakistan. "
            "The mosque has had a varied history beyond worship: during the Sikh Empire under Ranjit Singh, "
            "parts of the complex were used as a military garrison and the courtyard housed stables, "
            "before the British colonial government later restored it for religious use. Extensive "
            "renovation took place in the 1960s under the Pakistani government to restore its original "
            "splendor, including its marble inlay work and frescoes. Today it remains an active mosque and "
            "a major symbol of Lahore's identity."
        ),
        "year_built": "1673 CE",
        "latitude": 31.5881,
        "longitude": 74.3103,
        "image_urls": ["/assets/images/badshahi-mosque/1.jpg", "/assets/images/badshahi-mosque/2.jpg", "/assets/images/badshahi-mosque/3.jpg"],
        "video_id": "4qFXlyhacdo",
        "interesting_facts": [
            "It was the largest mosque in the world for over 300 years after construction.",
            "Its courtyard can accommodate tens of thousands of worshippers at once.",
            "During Sikh rule, the mosque complex was repurposed as a military garrison.",
            "The mosque's design influenced later mosque architecture across South Asia."
        ]
    },
    {
        "name": "Rohtas Fort",
        "slug": "rohtas-fort",
        "city": "Jhelum",
        "province": "Punjab",
        "description": "A massive 16th-century fort built by Sher Shah Suri to guard a key route to Kashmir.",
        "history": (
            "Rohtas Fort was built between 1541 and 1548 by Sher Shah Suri, the Pashtun ruler who briefly "
            "displaced the Mughal Emperor Humayun and founded the Suri Empire. The fort was constructed "
            "primarily as a military stronghold to subdue the rebellious Gakhar tribes of the region and "
            "to guard the strategic route connecting Lahore to the north and Kashmir. Spanning roughly 4 "
            "kilometers of massive stone walls with 68 bastions and 12 monumental gates, Rohtas Fort is "
            "considered one of the finest surviving examples of early Muslim military architecture in South "
            "Asia, combining Pashtun, Persian, and Indian architectural influences. Unlike most forts of its "
            "era, Rohtas was never conquered in battle and saw relatively little military action - its "
            "primary value was as a deterrent and administrative center. The fort's massive scale and "
            "engineering, particularly its gates such as the Sohail Gate and Shah Chandwali Gate, reflect "
            "the sophistication of mid-16th century fortification design. It was designated a UNESCO World "
            "Heritage Site in 1997."
        ),
        "year_built": "1541-1548 CE",
        "latitude": 32.9656,
        "longitude": 73.5891,
        "image_urls": ["/assets/images/rohtas-fort/1.jpg", "/assets/images/rohtas-fort/2.jpg", "/assets/images/rohtas-fort/3.jpg"],
        "video_id": "qjGXujh0oRc",
        "interesting_facts": [
            "Rohtas Fort's walls stretch over 4 kilometers and include 68 bastions.",
            "It was built by Sher Shah Suri, who briefly defeated the Mughal Empire.",
            "The fort was never actually captured in battle throughout its history.",
            "Its design blends Pashtun, Persian, and Hindu architectural traditions."
        ]
    },
    {
        "name": "Harappa",
        "slug": "harappa",
        "city": "Sahiwal",
        "province": "Punjab",
        "description": "The Indus Valley Civilization's namesake city, one of the earliest urban settlements on Earth.",
        "history": (
            "Harappa is the site that gave its name to the entire Indus Valley (Harappan) Civilization, "
            "first excavated in the 1920s by archaeologists including Daya Ram Sahni. Dating back to "
            "around 3300 BCE, with its peak urban phase around 2600-1900 BCE, Harappa was one of the "
            "largest cities of its time, with an estimated population in the tens of thousands. Like "
            "Mohenjo-Daro, the city featured remarkably advanced urban planning: a grid-based street "
            "layout, standardized fired-brick construction, and sophisticated water management and "
            "sanitation systems. Harappa is particularly significant for the discovery of the Indus script "
            "- inscribed seals and tablets bearing a writing system that, despite decades of study, "
            "remains undeciphered to this day. The civilization engaged in long-distance trade, evidenced "
            "by artifacts found as far as Mesopotamia. Unfortunately, much of the original site suffered "
            "damage in the 19th century when British engineers used Harappan bricks as ballast for railway "
            "construction, destroying significant portions of the ancient city before its archaeological "
            "value was recognized. Today, Harappa is a protected archaeological site and museum complex."
        ),
        "year_built": "c. 3300 BCE",
        "latitude": 30.6282,
        "longitude": 72.8651,
        "image_urls": ["/assets/images/harappa/1.jpg", "/assets/images/harappa/2.jpg", "/assets/images/harappa/3.jpg"],
        "video_id": "VdVPwUpL2bY",
        "interesting_facts": [
            "The Indus script found at Harappa remains undeciphered by modern scholars.",
            "19th-century railway builders used ancient Harappan bricks as track ballast.",
            "Harappa gave its name to the entire Indus Valley Civilization.",
            "Trade artifacts link Harappa to civilizations as far away as Mesopotamia."
        ]
    },
    {
        "name": "Katas Raj Temples",
        "slug": "katas-raj-temples",
        "city": "Chakwal",
        "province": "Punjab",
        "description": "An ancient Hindu temple complex centered around a sacred pond, with roots in Hindu mythology.",
        "history": (
            "The Katas Raj Temples are a complex of several Hindu temples, a sacred pond, and other "
            "structures built around a body of water held sacred in Hindu tradition. According to legend, "
            "the pond was formed from the tears Lord Shiva shed in grief over the death of his wife Sati - "
            "'Katas' is believed to derive from 'Kataksh', meaning tears in Sanskrit. The exact origins of "
            "the temple complex are debated among historians, with some structures dating to as early as "
            "the 6th to 8th centuries CE, though most surviving buildings date from later periods through "
            "the medieval era. The site is also mentioned in connection with the Mahabharata, with local "
            "tradition holding that the Pandava brothers stayed here during their exile. Katas Raj remained "
            "an active pilgrimage site for centuries until Partition in 1947, after which the local Hindu "
            "population significantly declined. In recent years, the Pakistani government has invested in "
            "restoring the complex, and it has become a site of renewed Hindu pilgrimage, particularly "
            "during the annual Maha Shivaratri festival, alongside growing interest from heritage tourists."
        ),
        "year_built": "c. 6th-8th century CE",
        "latitude": 32.7706,
        "longitude": 72.9319,
        "image_urls": ["/assets/images/katas-raj-temples/1.jpg", "/assets/images/katas-raj-temples/2.jpg", "/assets/images/katas-raj-temples/3.jpg"],
        "video_id": "sL71OyaPv94",
        "interesting_facts": [
            "Legend says the sacred pond formed from Lord Shiva's tears of grief.",
            "The site is linked to the Mahabharata, where the Pandavas reportedly stayed in exile.",
            "Maha Shivaratri festival draws Hindu pilgrims to the site annually.",
            "The pond's water levels have dropped in recent decades due to nearby industrial activity."
        ]
    },
    {
        "name": "Minar-e-Pakistan",
        "slug": "minar-e-pakistan",
        "city": "Lahore",
        "province": "Punjab",
        "description": "A national monument marking the site where the 1940 Lahore Resolution was passed.",
        "history": (
            "Minar-e-Pakistan is a national monument built to commemorate the site where the All-India "
            "Muslim League passed the Lahore Resolution on March 23, 1940 - the formal political "
            "declaration calling for the creation of independent Muslim states in South Asia, widely "
            "regarded as the foundational document leading to Pakistan's eventual creation in 1947. "
            "Construction of the tower began in 1960 and was completed in 1968, designed by Murat Khan, a "
            "Pakistani architect. The monument's design deliberately blends architectural styles found "
            "across Pakistan's regions and history, incorporating Mughal, Islamic, and modern elements, "
            "intended to symbolize national unity across diverse provinces. The tower stands at "
            "approximately 60 meters (196 feet) and is surrounded by gardens forming Greater Iqbal Park "
            "(formerly Minto Park), the same grounds where the original 1940 session took place. "
            "Minar-e-Pakistan has since become one of the country's most significant national symbols, "
            "the site of official ceremonies, and a popular gathering place for Lahore residents, "
            "especially around Pakistan's Independence Day and Republic Day commemorations."
        ),
        "year_built": "1960-1968 CE",
        "latitude": 31.5925,
        "longitude": 74.3103,
        "image_urls": ["/assets/images/minar-e-pakistan/1.jpg", "/assets/images/minar-e-pakistan/2.jpg", "/assets/images/minar-e-pakistan/3.jpg"],
        "video_id": "bGurLQ8GR9c",
        "interesting_facts": [
            "It marks the exact site of the 1940 Lahore Resolution, a key step toward Pakistan's founding.",
            "The tower's design intentionally blends architectural styles from across Pakistan's regions.",
            "It stands roughly 60 meters tall within Greater Iqbal Park.",
            "It's a focal point for Pakistan's national holidays and public gatherings."
        ]
    },
    {
        "name": "Kartarpur Gurdwara",
        "slug": "kartarpur-gurdwara",
        "city": "Narowal",
        "province": "Punjab",
        "description": "One of Sikhism's holiest sites, where Guru Nanak spent his final years and passed away.",
        "history": (
            "Gurdwara Darbar Sahib Kartarpur is one of the most sacred sites in Sikhism, marking the place "
            "where Guru Nanak, the founder of Sikhism, settled, farmed, and lived out his final 18 years "
            "before passing away in 1539. The town of Kartarpur was founded by Guru Nanak himself after his "
            "missionary travels, and the gurdwara built here is considered second in spiritual significance "
            "only to the Golden Temple in Amritsar for many Sikhs. Following the Partition of India in "
            "1947, the site fell within Pakistan, just a few kilometers from the Indian border, separating "
            "it from the majority of the Sikh population in India. For decades, Sikh pilgrims from India "
            "could only view the gurdwara from a distance using binoculars at a border viewing point. This "
            "changed dramatically in November 2019 with the opening of the Kartarpur Corridor, a visa-free "
            "border crossing negotiated between Pakistan and India that allows Indian Sikh pilgrims direct "
            "access to the gurdwara for the first time in over seven decades - a rare moment of cross-border "
            "cooperation between the two nations specifically for religious pilgrimage."
        ),
        "year_built": "Founded c. 1522 CE; current structure rebuilt 1925",
        "latitude": 32.0567,
        "longitude": 74.8939,
        "image_urls": ["/assets/images/kartarpur-gurdwara/1.jpg", "/assets/images/kartarpur-gurdwara/2.jpg", "/assets/images/kartarpur-gurdwara/3.jpg"],
        "video_id": "rLiyijnle2o",
        "interesting_facts": [
            "Guru Nanak spent the final 18 years of his life here before passing away in 1539.",
            "For decades, Indian Sikhs could only view it from a border viewing point using binoculars.",
            "The Kartarpur Corridor, opened in 2019, allows visa-free pilgrim access from India.",
            "It is considered the second-holiest Sikh site after the Golden Temple in Amritsar."
        ]
    },
    {
        "name": "Shalimar Gardens",
        "slug": "shalimar-gardens",
        "city": "Lahore",
        "province": "Punjab",
        "description": "A terraced Mughal garden complex built by Emperor Shah Jahan in 1641, famed for its fountains.",
        "history": (
            "The Shalimar Gardens were laid out in 1641 by Mughal Emperor Shah Jahan, the same emperor "
            "behind the Taj Mahal, as a royal pleasure garden in the classic Persian-Mughal char bagh "
            "(four-garden) style. The complex is built across three descending terraces, each with its own "
            "name and elevation, using the natural slope of the land to create cascading water features. "
            "Originally fed by a canal specifically engineered to bring water from the Ravi River area, the "
            "gardens once contained over 410 fountains along with marble pavilions, waterfalls, and "
            "reflecting pools, representing the pinnacle of Mughal landscape architecture and engineering. "
            "The gardens were designed not just for beauty but as a statement of imperial power and "
            "sophistication, reflecting Mughal ideals of paradise on Earth drawn from Persian garden "
            "traditions. Later rulers, including the Sikh Empire and British colonial administration, made "
            "alterations and additions to the site, though much of the original Mughal character survives. "
            "Shalimar Gardens was inscribed as a UNESCO World Heritage Site in 1981, jointly with Lahore "
            "Fort, recognizing both as outstanding examples of Mughal architectural and garden design."
        ),
        "year_built": "1641-1642 CE",
        "latitude": 31.5895,
        "longitude": 74.3796,
        "image_urls": ["/assets/images/shalimar-gardens/1.jpg", "/assets/images/shalimar-gardens/2.jpg", "/assets/images/shalimar-gardens/3.jpg"],
        "video_id": "2oazKCWAg",
        "interesting_facts": [
            "The gardens originally featured over 410 fountains across three terraces.",
            "They were built in the Persian 'char bagh' (four-garden) tradition.",
            "A dedicated canal was engineered just to supply water to the gardens.",
            "It shares its UNESCO World Heritage status jointly with the nearby Lahore Fort."
        ]
    },
]


def seed():
    db = SessionLocal()
    try:
        # Clear existing rows so re-running this script doesn't create duplicates
        deleted = db.query(HistoricalPlace).delete()
        db.commit()
        print(f"Cleared {deleted} existing rows.")

        for place_data in PLACES:
            place = HistoricalPlace(
                name=place_data["name"],
                slug=place_data["slug"],
                city=place_data["city"],
                province=place_data["province"],
                description=place_data["description"],
                history=place_data["history"],
                year_built=place_data["year_built"],
                latitude=place_data["latitude"],
                longitude=place_data["longitude"],
                image_urls=json.dumps(place_data["image_urls"]),
                video_id=place_data["video_id"],
                interesting_facts=json.dumps(place_data["interesting_facts"]),
            )
            db.add(place)

        db.commit()
        print(f"Seeded {len(PLACES)} places successfully.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()