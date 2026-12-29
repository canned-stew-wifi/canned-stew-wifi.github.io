# Amazon partner IDs. Empty = no Amazon links and no notice in that language.
# Amazon's rules: link straight to the product page, never type in Amazon prices or stock by hand.
AMAZON = {'en': '', 'de': 'dosenfleischw-21'}
AMAZON_HOST = {'en': 'www.amazon.com', 'de': 'www.amazon.de'}
# Product pages; keys are the kit items from kit.py. Add a US list once there is a US ID.
ASIN = {'en': {}, 'de': {
    'card': 'B0DJ6KGXKB', 'board': 'B0G6YWJGDR', 'deck': 'B0FBGXS7GL', 'solar': 'B0H45M25CP',
    'ht': 'B07DYCXZM6', 'cb': 'B08MKTDPJC', 'whip': 'B001UAUEAK', 'hdd': 'B06W55K9N6'}}
AMAZON_LABEL = {'en': 'Amazon (ad)', 'de': 'Amazon (Anzeige)'}
AMAZON_NOTICE = {
    'en': 'As an Amazon Associate I earn from qualifying purchases. Links marked “ad” are affiliate links. The price stays the same for you.',
    'de': 'Als Amazon-Partner verdiene ich an qualifizierten Verkäufen. Links mit dem Zusatz „Anzeige“ sind Partnerlinks: Kaufst du darüber etwas, bekomme ich eine Provision, und für dich bleibt der Preis gleich.',
}
AMAZON_PRICE = {
    'en': 'The prices are from the shops named here, not from Amazon.',
    'de': 'Die Preise stammen von den genannten Shops, nicht von Amazon.',
}
