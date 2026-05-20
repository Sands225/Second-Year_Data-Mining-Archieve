from itertools import combinations

# Menghitung Support
def get_support(transactions, itemset):
    # Menghitung nilai support:
    # support = jumlah transaksi yang mengandung itemset / total transaksi
    count = 0
    for t in transactions:
        # cek apakah itemset merupakan subset dari transaksi
        if itemset.issubset(t):
            count += 1

    return count / len(transactions)


# Generate Candidates
def generate_candidates(prev_frequent, k):
    # Membentuk kandidat itemset baru dari frequent itemset sebelumnya
    candidates = set()
    prev_list = list(prev_frequent)

    for i in range(len(prev_list)):
        for j in range(i + 1, len(prev_list)):
            # Join dua itemset
            union = prev_list[i] | prev_list[j]

            # Hanya ambil yang panjangnya sesuai k
            if len(union) == k:
                candidates.add(union)

    return candidates


# Main function apriori
def apriori(transactions, min_support):
    # Mengubah setiap item transaksi menjadi set
    transactions = list(map(set, transactions))

    # Menyimpan semua nilai support
    support_data = {}

    # Step 1: 1-itemset
    # Ambil semua item unik dari transaksi
    items = set(item for t in transactions for item in t)
    print(f"debug: \n{items}")

    current_frequent = set()

    for item in items:
        itemset = frozenset([item])
        support = get_support(transactions, itemset)

        # Seleksi berdasarkan minimum support
        if support >= min_support:
            current_frequent.add(itemset)
            support_data[itemset] = support

    # Simpan L1
    frequent_itemsets = [current_frequent]


    # Step 2
    k = 2
    while current_frequent:
        # Generate kandidat Ck dari Lk-1
        candidates = generate_candidates(current_frequent, k)

        next_frequent = set()

        for c in candidates:
            support = get_support(transactions, c)

            # Seleksi kandidat menjadi frequent itemset
            if support >= min_support:
                next_frequent.add(c)
                support_data[c] = support

        # Jika tidak ada kandidat yang lolos maka berhenti
        if not next_frequent:
            break

        # Simpan hasil Lk
        frequent_itemsets.append(next_frequent)

        # Update untuk iterasi berikutnya
        current_frequent = next_frequent
        k += 1

    return frequent_itemsets, support_data


# Generate ALL Rules
def generate_all_rules(frequent_itemsets, support_data, min_conf):
    # Membentuk association rules dari frequent itemsets
    rules = []

    for level in frequent_itemsets:
        for itemset in level:

            # Minimal 2 item untuk bisa jadi rule
            if len(itemset) < 2:
                continue

            # Membentuk antecedent & consequent
            for i in range(1, len(itemset)):
                for antecedent in combinations(itemset, i):

                    antecedent = frozenset(antecedent)
                    consequent = itemset - antecedent

                    # Pastikan antecedent ada supportnya
                    if antecedent in support_data:

                        # Confidence
                        confidence = (
                            support_data[itemset]
                            / support_data[antecedent]
                        )

                        # Seleksi minimum confidence
                        if confidence >= min_conf:

                            # Score
                            score = (
                                support_data[itemset]
                                * confidence
                            )

                            rules.append((
                                set(antecedent),
                                set(consequent),
                                confidence,
                                support_data[itemset],
                                score
                            ))

    return rules


# Example Usage
if __name__ == "__main__":

    # Dataset transaksi
    transactions = [
        ['susu', 'gula', 'teh'],
        ['teh', 'gula', 'roti'],
        ['teh', 'gula'],
        ['susu', 'roti'],
        ['susu', 'gula', 'roti'],
        ['teh', 'gula'],
        ['gula', 'kopi', 'susu'],
        ['gula', 'kopi', 'susu'],
        ['susu', 'roti', 'kopi'],
        ['gula', 'teh', 'kopi']
    ]

    # Jalankan Apriori
    freq_itemsets, support_data = apriori(transactions, min_support=0.2)


    # Output Frequent Itemsets
    print("=== Frequent Itemsets ===")
    for i, level in enumerate(freq_itemsets, start=1):
        print(f"\n{i}-itemsets:")
        for itemset in level:
            print(set(itemset), "| support:", round(support_data[itemset], 2))


    # Generate Association Rules
    all_rules = generate_all_rules(freq_itemsets, support_data, min_conf=0.2)

    print("\n=== Association Rules ===")
    for a, c, conf, supp, score in all_rules:
        print(
            f"{str(a):<20} => {str(c):<20} "
            f"| conf: {conf:>6.2f} "
            f"| supp: {supp:>6.2f} "
            f"| score: {score:>6.2f}"
        )
