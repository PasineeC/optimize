"""
Write a function named culture_tf_idf.
The function takes an argument:
a list of filenames each describing a culture.
The function goes through all files in the specific path,
computes TF-IDF for every file and every word in it,
and return a nested dictionary of the results.
The resulting dictionary is nested in a way
that the first level key is a document name
and the second level key is a word.
"""

import math

def clean_words(m):
    """
    Cleans a string by removing newlines and periods, converting to lowercase,
    and standardizing spaces.
    """
    m = m.replace('\n', ' ')
    m = m.replace('.', ' ')
    # Replace multiple spaces with a single space
    while '  ' in m:
        m = m.replace('  ', ' ')
    m = m.lower()
    return m

def nice_print2Ddict(d):
    """
    Prints a nested dictionary in a sorted, readable format.
    """
    dkeys = list(d.keys())
    dkeys.sort()

    for k in dkeys:
        print('\n', k)
        d2 = d[k]
        k2s = list(d2.keys())
        k2s.sort()
        print('*', end=' ')
        for k2 in k2s:
            print("{}:{:.3f}".format(k2, d2[k2]), end='; ')
    print()


def culture_tf_idf(culture_list):
    """
    Calculates the TF-IDF for words in a list of documents.

    Args:
        culture_list (list): A list of file paths to the documents.

    Returns:
        dict: A nested dictionary where the first key is the document name
              and the second key is a word, with the TF-IDF score as the value.
    """
    ####################################################
    # Find f[t,d] ~ as a dictionary of dictionaries
    # Ftd: dict (key=doc) of dict's (key=term)
    ####################################################
    Ftd = {}
    for c in culture_list:
        d = {}
        try:
            with open(c, 'r', encoding='utf-8') as f:
                # The first line is treated as a header and ignored for word counts
                f.readline()
                msg = f.read()

                msg = clean_words(msg)
                words = msg.split()

                for t in words:
                    if t: # Ensure the word is not an empty string
                        d[t] = d.get(t, 0) + 1
            Ftd[c] = d
        except FileNotFoundError:
            print("Warning: File not found at %d. Skipping."%c)
            continue

    ########################################################
    # IDF Calculation
    # * N: Total number of documents
    # * Nt: Number of documents containing a specific term
    ########################################################
    N = len(Ftd)
    if N == 0:
        return {} # Return empty dict if no files were processed

    Nt = {}
    for d in Ftd:
        term_freq = Ftd[d]
        # Use set(term_freq.keys()) to count each term only once per document
        for t in set(term_freq.keys()):
            Nt[t] = Nt.get(t, 0) + 1

    ########################################################
    # Compute TF-IDF
    # Result is a dict (key=doc) of dict (key=term)
    ########################################################
    TF_IDF = {}
    for d in Ftd:
        term_freq = Ftd[d]
        sum_all_ftd = sum(term_freq.values())

        if sum_all_ftd == 0:
            continue # Skip documents with no words

        tfidf_ = {}
        ########################################################
        # Calculate TF-IDF for each term in the document
        # Formula: (ftd / sum_all_ftd) * log(N / (1 + Nt))
        ########################################################
        for t, ftd in term_freq.items():
            tf = ftd / sum_all_ftd
            nt = Nt.get(t, 0) # Get the document frequency for term t
            idf = math.log(N / (1 + nt))
            tfidf_[t] = tf * idf

        TF_IDF[d] = tfidf_

    return TF_IDF


if __name__ == '__main__':
    # Create dummy files for testing
    # This setup assumes the script is run in a directory where it can create a 'short' folder.

    files_data = {
        'chinese.txt': "China\nChinese speaks loudly.\nThey associate loudly speaking with good health.\nThey value good health and longevity highly.",
        'thai.txt': "Thai\nThai speaks softly.\nThey associate soft speaking with good manner.\nThey value fun and good food.",
        'japanese.txt': "Japan\nJapanese is polite.\nThey speaks formally.\nThey value responsibility and politeness.",
        'westerner.txt': "Western\nWesterner is individualized.\nThey have relatively large personal space.\nThey value freedom of speech and individualism."
    }

    for path, data in files_data.items():
        with open(path, 'w', encoding='utf-8') as f:
            f.write(data)

    cultures = list(files_data.keys())
    res = culture_tf_idf(cultures)
    nice_print2Ddict(res)
