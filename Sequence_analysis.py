# DNA Sequence Analysis Project

def analyze_dna(sequence):

    sequence = sequence.upper()

    # Count nucleotides
    A = sequence.count('A')
    T = sequence.count('T')
    G = sequence.count('G')
    C = sequence.count('C')

    # Calculate length
    length = len(sequence)

    # Calculate GC content
    if length > 0:
        gc_content = ((G + C) / length) * 100
    else:
        gc_content = 0

    print("DNA Sequence Analysis")
    print("---------------------")
    print("Sequence:", sequence)
    print("Length:", length)
    print("A:", A)
    print("T:", T)
    print("G:", G)
    print("C:", C)
    print("GC Content:", round(gc_content, 2), "%")


# Sample DNA sequence
dna = "ATGCGTACGTAGCTAGCTAG"

analyze_dna(dna)
