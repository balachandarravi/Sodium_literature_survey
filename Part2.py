# from pyalex import Works
# import pandas as pd
# import re

# # ==============================
# # SETTINGS
# # ==============================

# SEARCH_QUERY = "high entropy alloy electrocatalyst core shell"

# START_YEAR = 2015
# END_YEAR = 2025
# OUTPUT_FILE = "HEA_Electrocatalyst_CoreShell_CLEAN.csv"

# # ==============================
# # STRICT SCIENTIFIC FILTER
# # ==============================

# def strict_check(text):
#     text = text.lower()

#     # Normalize dash variations
#     text = text.replace("‐", "-").replace("–", "-")

#     hea_condition = (
#         "high entropy alloy" in text or
#         "high-entropy alloy" in text or
#         "high entropy alloys" in text or
#         "high-entropy alloys" in text or
#         "hea" in text
#     )

#     electrocatalyst_condition = (
#         "electrocatalyst" in text or
#         "electrocatalysis" in text
#     )

#     core_shell_condition = (
#         "core shell" in text or
#         "core-shell" in text or
#         "core/shell" in text
#     )

#     return hea_condition and electrocatalyst_condition and core_shell_condition


# # ==============================
# # ABSTRACT RECONSTRUCTION
# # ==============================

# def reconstruct_abstract(inverted_index):
#     if not inverted_index:
#         return ""

#     word_positions = []
#     for word, positions in inverted_index.items():
#         for pos in positions:
#             word_positions.append((pos, word))

#     word_positions = sorted(word_positions)
#     abstract = " ".join([word for _, word in word_positions])
#     return abstract


# # ==============================
# # COMPOSITION EXTRACTION
# # ==============================

# def extract_compositions(text):
#     """
#     Extract patterns like:
#     FeCoNi, FeCoNiCu, NiFeCoMnCr, etc.
#     """
#     pattern = r'\b([A-Z][a-z]?(?:[A-Z][a-z]?){2,6})\b'
#     matches = re.findall(pattern, text)

#     compositions = []

#     for comp in matches:
#         elements = re.findall(r'[A-Z][a-z]?', comp)

#         # Keep only if >=3 unique elements
#         if len(set(elements)) >= 3:
#             compositions.append(comp)

#     return list(set(compositions))


# def classify_composition(comp):
#     elements = re.findall(r'[A-Z][a-z]?', comp)
#     count = len(set(elements))

#     if count == 3:
#         return "Ternary"
#     elif count == 4:
#         return "Quaternary"
#     elif count >= 5:
#         return "High-Entropy (>=5 elements)"
#     else:
#         return "Other"


# # ==============================
# # DATA COLLECTION
# # ==============================

# rows = []
# seen_dois = set()

# works = (
#     Works()
#     .search(SEARCH_QUERY)
#     .filter(
#         publication_year=f"{START_YEAR}-{END_YEAR}",
#         type="article"
#     )
#     .paginate(per_page=200)
# )

# print("🔎 Fetching and smart-filtering papers...\n")

# for page in works:
#     for w in page:
#         title = w.get("title", "")
#         doi = w.get("doi", "")
#         year = w.get("publication_year", "")

#         # Skip if DOI missing or already processed
#         if not doi or doi in seen_dois:
#             continue

#         journal = ""
#         loc = w.get("primary_location")
#         if loc and loc.get("source"):
#             journal = loc["source"].get("display_name", "")

#         abstract = reconstruct_abstract(w.get("abstract_inverted_index"))
#         full_text = f"{title} {abstract}"

#         # Apply strict scientific filter
#         if not strict_check(full_text):
#             continue

#         # Extract alloy compositions
#         compositions = extract_compositions(full_text)

#         if not compositions:
#             continue

#         # Mark DOI as processed
#         seen_dois.add(doi)

#         # Determine max element count in paper
#         max_elements = 0
#         category = "Other"

#         for comp in compositions:
#             elements = re.findall(r'[A-Z][a-z]?', comp)
#             count = len(set(elements))
#             if count > max_elements:
#                 max_elements = count
#                 category = classify_composition(comp)

#         rows.append({
#             "Year": year,
#             "Title": title,
#             "DOI": doi,
#             "Journal": journal,
#             "Compositions_Found": ", ".join(compositions),
#             "Max_Element_Count": max_elements,
#             "Category": category
#         })


# # ==============================
# # SAVE RESULTS
# # ==============================

# df = pd.DataFrame(rows)

# if not df.empty:
#     df = df.sort_values(by="Year", ascending=False)
#     df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")
#     print(f"\n✅ Done. {len(df)} unique papers saved.")
# else:
#     print("\n⚠️ No papers matched criteria.")



from pyalex import Works
import pandas as pd
import re

# ==============================
# SETTINGS
# ==============================

SEARCH_QUERY = "high entropy alloy catalyst nanostructure"

START_YEAR = 2015
END_YEAR = 2025
OUTPUT_FILE = "HEA_Electrocatalyst_Loose.csv"

# ==============================
# FLEXIBLE SCIENTIFIC FILTER
# ==============================

def flexible_check(text):
    text = text.lower()

    # Normalize dash variations
    text = text.replace("‐", "-").replace("–", "-")

    hea_condition = (
        "high entropy alloy" in text or
        "high-entropy alloy" in text or
        "high entropy alloys" in text or
        "high-entropy alloys" in text or
        "hea" in text
    )

    catalysis_condition = (
        "electrocatalyst" in text or
        "electrocatalysis" in text or
        "catalyst" in text or
        "oer" in text or
        "her" in text or
        "orr" in text
    )

    structure_condition = (
        "core shell" in text or
        "core-shell" in text or
        "core/shell" in text or
        "heterostructure" in text or
        "surface segregation" in text or
        "layered structure" in text or
        "nanostructure" in text
    )

    # Require HEA + (catalysis OR structure)
    return hea_condition and (catalysis_condition or structure_condition)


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

print("🔎 Fetching and loosely filtering papers...\n")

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

        if not flexible_check(full_text):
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
    print(f"\n✅ Done. {len(df)} papers saved.")
else:
    print("\n⚠️ No papers matched criteria.")
