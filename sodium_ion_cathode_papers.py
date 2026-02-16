# from pyalex import Works
# import pandas as pd

# SEARCH_QUERY = '"sodium-ion" AND aqueous AND battery AND cathode'
# START_YEAR = 2015
# END_YEAR = 2025
# OUTPUT_FILE = "Sodium_Aqueous_Cathode_Strict.csv"

# rows = []

# works = (
#     Works()
#     .search(SEARCH_QUERY)
#     .filter(
#         publication_year=f"{START_YEAR}-{END_YEAR}",
#         type="article"
#     )
#     .paginate(per_page=200)
# )

# for page in works:
#     for w in page:
#         title = w.get("title", "")
#         doi = w.get("doi", "")
#         year = w.get("publication_year", "")
#         citations = w.get("cited_by_count", 0)

#         journal = ""
#         loc = w.get("primary_location")
#         if loc and loc.get("source"):
#             journal = loc["source"].get("display_name", "")

#         rows.append({
#             "Year": year,
#             "Title": title,
#             "DOI": doi,
#             "Journal": journal,
#             "Citations": citations
#         })

# df = pd.DataFrame(rows)
# df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")

# print(f"✅ Done. {len(df)} papers saved.")



from pyalex import Works
import pandas as pd

# ==============================
# SETTINGS
# ==============================

SEARCH_QUERY = "sodium ion aqueous battery cathode"
START_YEAR = 2015
END_YEAR = 2025
OUTPUT_FILE = "Sodium_Aqueous_Cathode_ULTRA_STRICT.csv"

# ==============================
# STRICT FILTER FUNCTION
# ==============================

def strict_check(text):
    text = text.lower()

    # normalize dash variations
    text = text.replace("‐", "-").replace("–", "-")

    sodium_condition = (
        "sodium-ion" in text or
        "sodium ion" in text
    )

    aqueous_condition = "aqueous" in text
    battery_condition = "battery" in text
    cathode_condition = "cathode" in text

    return sodium_condition and aqueous_condition and battery_condition and cathode_condition


# ==============================
# ABSTRACT RECONSTRUCTION
# ==============================

def reconstruct_abstract(inverted_index):
    if not inverted_index:
        return ""

    word_positions = []
    for word, positions in inverted_index.items():
        for pos in positions:
            word_positions.append((pos, word))

    word_positions = sorted(word_positions)
    abstract = " ".join([word for _, word in word_positions])
    return abstract


# ==============================
# DATA COLLECTION
# ==============================

rows = []
seen_dois = set()

works = (
    Works()
    .search(SEARCH_QUERY)
    .filter(
        publication_year=f"{START_YEAR}-{END_YEAR}",
        type="article"
    )
    .paginate(per_page=200)
)

print("🔎 Fetching and strictly filtering sodium-ion aqueous cathode papers...\n")

for page in works:
    for w in page:
        title = w.get("title", "")
        doi = w.get("doi", "")
        year = w.get("publication_year", "")

        if not doi or doi in seen_dois:
            continue

        journal = ""
        loc = w.get("primary_location")
        if loc and loc.get("source"):
            journal = loc["source"].get("display_name", "")

        abstract = reconstruct_abstract(w.get("abstract_inverted_index"))
        full_text = f"{title} {abstract}"

        if not strict_check(full_text):
            continue

        seen_dois.add(doi)

        rows.append({
            "Year": year,
            "Title": title,
            "DOI": doi,
            "Journal": journal
        })

df = pd.DataFrame(rows)

if not df.empty:
    df = df.sort_values(by="Year", ascending=False)
    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")
    print(f"\n✅ Done. {len(df)} strictly matched papers saved.")
else:
    print("\n⚠️ No papers matched criteria.")
