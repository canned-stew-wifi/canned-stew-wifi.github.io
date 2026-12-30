# Amazon. Rules: link straight to the product page, never type in Amazon prices or stock by hand, mark partner links as ads.
# EU links carry the German partner ID. German pages show only these.
# US links carry the American one: an ID only counts in the program of its own store.
TAG_EU = 'dosenfleischw-21'
TAG_US = 'cannedstewwif-20'
EU = {'card': 'B0DJ6KGXKB', 'board': 'B0G6YWJGDR', 'deck': 'B0FBGXS7GL', 'solar': 'B0H45M25CP', 'ht': 'B07DYCXZM6',
      'cb': 'B08MKTDPJC', 'whip': 'B001UAUEAK', 'hdd': 'B06W55K9N6', 'bank': 'B0D4MDHB21', 'bridge': 'B0CX85WC61', 'rug': 'B0744NCY4K', 'max': 'B0H4GL3SMR', 'pro': 'B0FP2CTBZH'}
# Stand-ins, because the exact product was not on amazon.com: board = Heltec V3, whip = Wilson Little Wil, halow = a pair of Heltec dongles V2
# (OpenMANET supports the V2 only; flashing a V1 can kill it).
# bridge: the US kit works at 5.8 GHz, which is not for home use in Germany, so Europe gets a 5 GHz kit made for the EU.
# halow is the exception to Amazon first: the shops that have it in stock come first ('first' in kit.py).
# rug = ADATA HD710 Pro 2 TB, black: a spinning drive, IP68 and drop tested by its maker.
# The label must always name what the link really opens.
US = {'max': 'B0H4GKFQM3', 'pro': 'B0FMRGLDLP', 'card': 'B0DJ6KGXKB', 'deck': 'B0FBGX1VP5', 'solar': 'B0FMDHBWX8', 'ht': 'B00KDZHLNG',
      'board': 'B0DHGZKCL1', 'whip': 'B001AAT94W', 'halow': 'B0FBRLQW4H',
      'cb': 'B00004VXNF', 'bill': 'B0F333H66F', 'bridge': 'B0DHG2Z8YG', 'rug': 'B0744NCY4K', 'hdd': 'B06W55K9N6', 'bank': 'B0D4MDHB21'}
# What the English pages say after "Amazon Europe" and "Amazon US": the band, or the model where it differs
NOTE_EU = {'max': ', 868 MHz', 'pro': ', 868 MHz', 'bridge': ': TP-Link EAP211-Bridge Kit', 'card': ', both bands', 'board': ', 868 MHz', 'deck': ', 868 MHz', 'solar': ', 868 MHz', 'ht': ': Motorola T42', 'cb': ': Albrecht AE 6110', 'whip': ': Albrecht ML-145'}
NOTE_US = {'max': ', 915 MHz', 'pro': ', 915 MHz', 'bridge': ': UeeVii CPE450 with a router', 'board': ': Heltec V3 with case, 915 MHz', 'whip': ': Wilson Little Wil', 'halow': ': Heltec HaLow Dongle V2, set of two', 'card': ', both bands', 'deck': ', 915 MHz', 'ht': ': Retevis RT22', 'cb': ': Uniden Pro 510 XL'}

def links(l, k):
    """[(label, address, is it a partner link)] for item k on the pages in language l"""
    eu = [(EU[k], TAG_EU)] if k in EU else []
    if l == 'de':
        return [('Amazon (Anzeige)', f'https://www.amazon.de/dp/{a}?tag={t}', 1) for a, t in eu]
    o = [(f'Amazon Europe{NOTE_EU.get(k, "")} (ad)', f'https://www.amazon.de/dp/{a}?tag={t}', 1) for a, t in eu]
    if k in US:
        o.insert(0, (f'Amazon US{NOTE_US.get(k, "")}' + (' (ad)' if TAG_US else ''), f'https://www.amazon.com/dp/{US[k]}' + (f'?tag={TAG_US}' if TAG_US else ''), 1 if TAG_US else 0))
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
