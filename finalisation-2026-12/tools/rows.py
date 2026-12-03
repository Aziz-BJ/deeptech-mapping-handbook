"""Scope, statuses and country list for the research-finalisation pass."""

IN_SCOPE = (5, 6, 7, 8, 9, 11, 12, 13, 14, 16, 18, 20, 21, 22, 23, 24, 25, 26,
            27, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 44, 45, 46, 47,
            48, 49, 50, 51, 52)
OUT_OF_SCOPE = (10, 15, 17, 19, 28, 29, 42, 43)
NUMERIC = (5, 7, 9, 11, 13, 14, 23, 32, 35, 37)

STATUSES = ("VERIFIED", "ABSENT", "NO-SERIES", "NOT-FOUND")
DONE = ("VERIFIED", "ABSENT", "NO-SERIES", "NOT-FOUND")
NO_SERIES_PREFIX = "No data:"
NOT_FOUND_NOTE = "Not found after full source check (Dec 2026)"

BANNED_DOMAINS = (
    "wikipedia.org", "grokipedia", "au-startups.com", "africarrieres.com",
    "statsandmarketinsights.com", "tracxn.com", "lesafriques.com",
    # compromised or lapsed official sites (mapping skill list)
    "inrb.net", "itra.tg", "unilurio.ac.mz", "beoogolab.org", "snas.org.sd",
    "finances.gov.bi", "moherst.gov.gm", "cirmf.org", "jabu.app", "basigo.com",
    "catalystfund.org", "futureafrica.vc", "gaecgh.org", "wassha.com",
    "cvtradeinvest.com", "ecotsz.co.za", "investeswatini.org.sz",
    "jgmust-edu.org", "innosl.com", "smartpredict.ai", "keamedicals.com",
    "varriwa.com", "frim.org.mw", "udsn.cg", "ibapgbissau.org", "anader.ci",
    "iend.org", "comesa.int", "techgistafrica.com", "www.csir.org.gh", "konza.go.ke", "algeriatech.news", "uncst.go.ug", "afri-carrieres.com",
    "ansi.ne",  # SEO-cloaked spam shown to search crawlers (Dec 2026)
    "nstc.org.zm",  # canonical and menu links redirected to ushort.org (Dec 2026)
)

# (tab name as exported to .xlsx, slug used for files, ISO3)
COUNTRIES = (
    ("Morocco", "morocco", "MAR"), ("South Africa", "southafrica", "ZAF"),
    ("Egypt", "egypt", "EGY"), ("Kenya", "kenya", "KEN"),
    ("Nigeria", "nigeria", "NGA"), ("Senegal", "senegal", "SEN"),
    ("Côte d’Ivoire", "cotedivoire", "CIV"), ("Ghana", "ghana", "GHA"),
    ("Tunisia", "tunisia", "TUN"), ("Algeria", "algeria", "DZA"),
    ("Somalia", "somalia", "SOM"), ("Rwanda", "rwanda", "RWA"),
    ("Ethiopia", "ethiopia", "ETH"), ("Uganda", "uganda", "UGA"),
    ("Mauritius", "mauritius", "MUS"), ("Tanzania", "tanzania", "TZA"),
    ("Namibia", "namibia", "NAM"), ("Zambia", "zambia", "ZMB"),
    ("Zimbabwe", "zimbabwe", "ZWE"), ("Botswana", "botswana", "BWA"),
    ("Cameroon", "cameroon", "CMR"), ("Malawi", "malawi", "MWI"),
    ("Democratic Republic of the Cong", "drc", "COD"),
    ("Mozambique", "mozambique", "MOZ"), ("Madagascar", "madagascar", "MDG"),
    ("Benin", "benin", "BEN"), ("Togo", "togo", "TGO"),
    ("Burkina Faso", "burkinafaso", "BFA"), ("Mali", "mali", "MLI"),
    ("Niger", "niger", "NER"), ("Cabo Verde", "caboverde", "CPV"),
    ("Seychelles", "seychelles", "SYC"), ("Libya", "libya", "LBY"),
    ("Sudan", "sudan", "SDN"), ("Angola", "angola", "AGO"),
    ("Gabon", "gabon", "GAB"), ("Republic of the Congo", "congo", "COG"),
    ("Sierra Leone", "sierraleone", "SLE"), ("Liberia", "liberia", "LBR"),
    ("Gambia", "gambia", "GMB"), ("Guinea", "guinea", "GIN"),
    ("Mauritania", "mauritania", "MRT"), ("Burundi", "burundi", "BDI"),
    ("Djibouti", "djibouti", "DJI"), ("Comoros", "comoros", "COM"),
    ("Eritrea", "eritrea", "ERI"), ("South Sudan", "southsudan", "SSD"),
    ("Chad", "chad", "TCD"), ("Central African Republic", "car", "CAF"),
    ("Equatorial Guinea", "equatorialguinea", "GNQ"),
    ("São Tomé and Príncipe", "saotome", "STP"),
    ("Guinea-Bissau", "guineabissau", "GNB"), ("Eswatini", "eswatini", "SWZ"),
    ("Lesotho", "lesotho", "LSO"),
)


def by_slug(slug):
    for c in COUNTRIES:
        if c[1] == slug:
            return c
    raise KeyError(slug)
