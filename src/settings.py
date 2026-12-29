# Amazon. Rules: link straight to the product page, never type in Amazon prices or stock by hand, mark partner links as ads.
# EU links carry the German partner ID. German pages show only these.
# US links are plain: nobody has confirmed that Amazon counts an amazon.com link with a German ID.
# Got a US ID (ends in -20)? Put it into TAG_US and the US links become marked partner links too.
TAG_EU = 'dosenfleischw-21'
TAG_US = ''
EU = {'card': 'B0DJ6KGXKB', 'board': 'B0G6YWJGDR', 'deck': 'B0FBGXS7GL', 'solar': 'B0H45M25CP', 'ht': 'B07DYCXZM6',
      'cb': 'B08MKTDPJC', 'whip': 'B001UAUEAK', 'hdd': 'B06W55K9N6', 'bank': 'B0D4MDHB21'}
# Not found as an exact product on amazon.com: Heltec V4 for 915 MHz, K40 with magnet mount, GL.iNet HaLowLink 2.
US = {'card': 'B0DJ6KGXKB', 'deck': 'B0FBGX1VP5', 'solar': 'B0FMDHBWX8', 'ht': 'B00KDZHLNG',
      'cb': 'B00004VXNF', 'bill': 'B0F333H66F', 'hdd': 'B06W55K9N6', 'bank': 'B0D4MDHB21'}
# What the English pages say after "Amazon Europe" and "Amazon US": the band, or the model where it differs
NOTE_EU = {'card': ', both bands', 'board': ', 868 MHz', 'deck': ', 868 MHz', 'solar': ', 868 MHz', 'ht': ': Motorola T42', 'cb': ': Albrecht AE 6110', 'whip': ': Albrecht ML-145'}
NOTE_US = {'card': ', both bands', 'deck': ', 915 MHz', 'ht': ': Retevis RT22', 'cb': ': Uniden Pro 510 XL'}

def links(l, k):
    """[(label, address, is it a partner link)] for item k on the pages in language l"""
    eu = [(EU[k], TAG_EU)] if k in EU else []
    if l == 'de':
        return [('Amazon (Anzeige)', f'https://www.amazon.de/dp/{a}?tag={t}', 1) for a, t in eu]
    o = [(f'Amazon Europe{NOTE_EU.get(k, "")} (ad)', f'https://www.amazon.de/dp/{a}?tag={t}', 1) for a, t in eu]
    if k in US:
        o.append((f'Amazon US{NOTE_US.get(k, "")}' + (' (ad)' if TAG_US else ''), f'https://www.amazon.com/dp/{US[k]}' + (f'?tag={TAG_US}' if TAG_US else ''), 1 if TAG_US else 0))
    return o

NOTICE = {
    'en': 'As an Amazon Associate I earn from qualifying purchases. Links marked “ad” are affiliate links: if you buy something through one, I get a commission, and the price stays the same for you.',
    'de': 'Als Amazon-Partner verdiene ich an qualifizierten Verkäufen. Links mit dem Zusatz „Anzeige“ sind Partnerlinks: Kaufst du darüber etwas, bekomme ich eine Provision, und für dich bleibt der Preis gleich.',
}
PRICE = {
    'en': 'The prices are from the shops named here, not from Amazon.',
    'de': 'Die Preise stammen von den genannten Shops, nicht von Amazon.',
}
BANDS = {'en': ' Take the Amazon link for the place where you live, because radios for Europe and for the US are different.', 'de': ''}
