#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 10:27:34 2026

@author: salinaberhe
"""
#FINAL PROJECT

standard_code = {
     "UUU": "F", "UUC": "F", "UUA": "L", "UUG": "L", "UCU": "S",
     "UCC": "S", "UCA": "S", "UCG": "S", "UAU": "Y", "UAC": "Y",
     "UAA": "*", "UAG": "*", "UGA": "*", "UGU": "C", "UGC": "C",
     "UGG": "W", "CUU": "L", "CUC": "L", "CUA": "L", "CUG": "L",
     "CCU": "P", "CCC": "P", "CCA": "P", "CCG": "P", "CAU": "H",
     "CAC": "H", "CAA": "Q", "CAG": "Q", "CGU": "R", "CGC": "R",
     "CGA": "R", "CGG": "R", "AUU": "I", "AUC": "I", "AUA": "I",
     "AUG": "M", "ACU": "T", "ACC": "T", "ACA": "T", "ACG": "T",
     "AAU": "N", "AAC": "N", "AAA": "K", "AAG": "K", "AGU": "S",
     "AGC": "S", "AGA": "R", "AGG": "R", "GUU": "V", "GUC": "V",
     "GUA": "V", "GUG": "V", "GCU": "A", "GCC": "A", "GCA": "A",
     "GCG": "A", "GAU": "D", "GAC": "D", "GAA": "E", "GAG": "E",
     "GGU": "G", "GGC": "G", "GGA": "G", "GGG": "G"}

hscale={"R":-4.5,"K":-3.9,"N":-3.5,"D":-3.5,"Q":-3.5,"E":-3.5,"H":-3.2,
        "P":-1.6,"Y":-1.3,"W":-0.9,"S":-0.8,"T":-0.7,"G":-0.4,"A":1.8,"M":1.9,
        "C":2.5,"F":2.8,"L":3.8,"V":4.2,"I":4.5}

#Function 1: TRANSLATE Reads in a DNA sequence fasta file,
#and outputs a Fasta file of protein translations and it
#should be able to do standard (eukaryotic) translation only.

#The first function reads in a fasta file of DNA sequences and:
# (1) Writes a file with the protein sequences (default name ->
#     translated_fasta.txt)
# (2) Returns a dictionary of the sequences with key = title, sequence = value
# If a fasta like called "dna.txt" looks like this:
# >seq1
# ATGGAG
# >seq2
# ATGAGA
#
# Then the dictionary will be: {'seq1':'ME','seq2':'MR'}
#
##TEST THIS FUNCTION WITH: fasta_aa_version.txt

def dna2prot(f1, f2="translated_fasta.txt"):
    """f1 is the name of the input fasta text file; f2 is the default name
       of the translated protein fasta file"""

    protd= {}
    
    fin = open(f1, "r")
    fout = open(f2, "w")

    fastit = ""
    dna = ""

    for x in fin:
        x = x.strip()

        if x[0] == ">":

            if dna != "":
                prot = ""
                rna = dna.replace("T","U")

                for i in range(0,len(rna),3):
                    codon = rna[i:i+3]

                    if codon in standard_code:
                        aa = standard_code[codon]
                    else:
                        aa = "X"

                    prot += aa

                    if aa == "*":
                        break

                protd[fastit] = prot
                out=str(">" + fastit + "\n")
                fout.write(out)
                out=str(prot + "\n")
                fout.write(out)

            fastit = x[1:]
            dna = ""

        else:
            dna += x

   
    prot = ""
    rna = dna.replace("T","U")

    for i in range(0,len(rna),3):
        codon = rna[i:i+3]

        if codon in standard_code:
            aa = standard_code[codon]
        else:
            aa = "X"

        prot += aa

        if aa == "*":
            break

    protd[fastit]=prot
    fout.write(">" + fastit + "\n")
    fout.write(prot + "\n")
    fin.close()
    fout.close()

    return protd


print(dna2prot("fasta_aa_version.txt"))          
                    
 



#Function 2: Reads in a dictionary of protein sequences (see dna2prot) and
# (1) Writes a table of amino acids counts for each protein
#     to a tab-separated text file.
# (2) Returns a dictionary of the data that looks like this:
#     {'seq1': [(A,7),(C,3), ... (Y,1)], 'seq2':[(A,2),(C,0), ... (Y,2)]}
#
# All the amino acids should be in the dictionary and if there are no examples
#   of a particular amino acid, the value would be zero

#The output file should look like this (with different values):
#(Put the AAs alphabetical too.)

"""
AminoAcid   A       C       D       ...    Total 
Seq1        7       3       9              100
Seq2 ...."""

def aa_counts(prot_dict,f2="aatable.txt"):
    return


#Function 3: Reads in a dictionary protein sequences, and finds
# all instances of the motif.
# (1) Writes a table of motifs and hits for each sequence (see below) 
#     to a tab-separated text file.
# (2) Returns a dictionary with a list of all the motifs. For example,
#     the motif "V[A-Z]R[ML]" might return
#     {'seq1': ['VVRL','VWRM'] 'seq2':[], 'seq3':['VFRL','VQRM']}

#The output file should look like this:

"""
SeqName     Motif       Hits            
Seq1        MN[A-Z]        2
Seq2        MN[A-Z]        0
Seq3        MN[A-Z]        1
""" 

def motif_finder(prot_dict, motif, f2="motifs.txt"):
    return

#Function 4: Reads in a dictionary protein sequences, scans all overlapping
# windows and calculates averge hydrophobicity
# (1) Writes a table of the avg scores (see below)
# (2) Returns a dictionary with a list hydrophobicity scores
#     {'seq1': [1.2, 0.5, -2.3] 'seq2':[-0.3, -0.1, 0.5]}

#The output file should look like this:
"""
            Window
SeqName     1     2     3                      
Seq1        1.2   0.5   -2.3
Seq2        -0.3 -0.1   0.5       
""" 

def hydrophobicity_analysis(prot_dict, window=5, f2="hydro.txt"):
    return
#---------------------------------------------------------------------------------
#BIOPYTHON EXERCISE - MASTERS STUDENTS
#---------------------------------------------------------------------------------
#
# You will need to install Biopython and dependencies, or a computer
#   where they are installed. 
#
# To write the functions, you can learn how to use Biopython using the
#   Biopython Tutorial under "Get Help" on: http://biopython.org/wiki/Main_Page
#   I recommend trying out Biopython code on the command line first.

# To use Biopython, you will need to import the Biopython libraries needed.
# Follow the Tutorial. You will certainly need to read about how Biopython
# stores sequence data.
#
#For example:
#
#from Bio import SeqIO

#
#PART 1 - You will need a Fasta file. One with MULTIPLE SEQUENCE RECORDS.
#   You can use the one in the tutorial (ls_orchid.fasta). 
#   See section 2.4.1  Simple FASTA parsing example

#FUNCTION NAME: ParseFastaFile
#PARAMETERS: 1 (File Name -a string of the name of a fasta sequence file)
#PURPOSE: The function should:
#           (1) Use Biopython to parse a fasta file with multiple sequences.
#           (2) Make a dictionary: The keys will be the gi number 
#               and the values the sequences.
#
# The gi number is the first number of the title.
# Example title sequence:
# >gi|2765657|emb|Z78532.1|CCZ78532 C.californicum 5.8S rRNA gene and ITS1 and ITS2 DNA
#
# For this entry you will want '2765657' as the key.
# This is the dictionary entry {'2765657':'CGTAACAAGGTTTCCGTAGGTGAACCTGCGGAAGGATCATTGTTGAGACAACAGAATATATGATCGAGTG...'}
#
#RETURN VALUES: The dictionary with ALL the entries.

#== FUNCTION 1 ==
def ParseFastaFile():
    return 

#---------------------------------------------------------------------------------
#PART 2 - You will need a Genbank file. One with MULTIPLE SEQUENCE RECORDS.
#   You can use the one in the tutorial (ls_orchid.gbk). 
#   See section 2.4.2  Simple GenBank parsing example
#   and section 4.2.3  SeqRecord objects from GenBank files


#FUNCTION NAME: GetGenbankInfo
#PARAMETERS: 1 (File Name -a string of the name of a GenBank sequence file)
#PURPOSE: The function should:
#           (1) Use Biopython to parse the GenBank file with multiple sequences.
#           (2) Make a dictionary -
#                   (i)  The key will be the record.id
#                   (ii) The value will be a LIST with two items:
#                       1. the description
#                       2. the sequence

# For instance, from this record (only top part shown):
"""
LOCUS       NC_005816               9609 bp    DNA     circular BCT 21-JUL-2008
DEFINITION  Yersinia pestis biovar Microtus str. 91001 plasmid pPCP1, complete
            sequence.
ACCESSION   NC_005816
VERSION     NC_005816.1  GI:45478711
PROJECT     GenomeProject:10638
"""
# The dictionary entry should be:
# {'NC_005816.1': [''Yersinia pestis biovar Microtus str. 91001 plasmid pPCP1, complete sequence.', ''TGTAACGAACGGTGCAATAGTGATCCACACCCAACGCCTGAAATCAGATCCAGG...CTG']
# 
#
#RETURN VALUES: The dictionary with ALL the entries.
#


#== FUNCTION 2 ==
def ParseGenbankFile():
    return

#---------------------------------------------------------------------------------
#PART 3 -   See sectons 3.8 Transcription AND 3.9  Translation
#   Note: Assume the sequence is a CODING STRAND (don't reverse complement).

#FUNCTION NAME: TranscribeTranslate
#PARAMETERS: 1 (A list of sequence nmers)
#PURPOSE: The function should:
#           (1) Iterate through the LIST of DNA sequence nmers. You make them up.
#           (2) Using Biopython, it should transcribe and then translate each sequence.
#           (3) These amino acid sequences should be stored in a list.
  
#RETURN VALUES: A LIST of all the amino acid sequences (strings)


#== FUNCTION 3 ==
def TranscribeTranslate():
    return

#---------------------------------------------------------------------------------
#PART 4 -  See section 9.6  EFetch: Downloading full records from Entrez
#       This function will use a pubmed ID number to fetch a file from the internet
#       and save it to a file on your computer, under the pubmed id name.

#FUNCTION NAME: FetchGenbankFile
#PARAMETERS: 1 (A string - Pubmed ID number)
#PURPOSE: The function should:
#           (1) Get the genbank file as text from the nucleotide database.
#           (2) Write it to a file. (See below)
#RETURN VALUES: 1 (True)

#== FUNCTION 4 ==
def FetchGenbankFile():
    return

"""
If you were to call the FetchGenbankFile with the following id:

x=FetchGenbankFile('186972394')

You should get a file named 186972394.gbk.txt in your computer with the Genbank file below.

From the tutorial:

>>> from Bio import Entrez
>>> Entrez.email = "A.N.Other@example.com"     # Always tell NCBI who you are
>>> handle = Entrez.efetch(db="nucleotide", id="186972394", rettype="gb", retmode="text")
>>> print handle.read()
LOCUS       EU490707                1302 bp    DNA     linear   PLN 05-MAY-2008
DEFINITION  Selenipedium aequinoctiale maturase K (matK) gene, partial cds;
            chloroplast.
ACCESSION   EU490707
VERSION     EU490707.1  GI:186972394
KEYWORDS    .
SOURCE      chloroplast Selenipedium aequinoctiale
  ORGANISM  Selenipedium aequinoctiale
            Eukaryota; Viridiplantae; Streptophyta; Embryophyta; Tracheophyta;
            Spermatophyta; Magnoliophyta; Liliopsida; Asparagales; Orchidaceae;
            Cypripedioideae; Selenipedium.
REFERENCE   1  (bases 1 to 1302)
  AUTHORS   Neubig,K.M., Whitten,W.M., Carlsward,B.S., Blanco,M.A.,
            Endara,C.L., Williams,N.H. and Moore,M.J.
  TITLE     Phylogenetic utility of ycf1 in orchids
  JOURNAL   Unpublished
REFERENCE   2  (bases 1 to 1302)
  AUTHORS   Neubig,K.M., Whitten,W.M., Carlsward,B.S., Blanco,M.A.,
            Endara,C.L., Williams,N.H. and Moore,M.J.
  TITLE     Direct Submission
  JOURNAL   Submitted (14-FEB-2008) Department of Botany, University of
            Florida, 220 Bartram Hall, Gainesville, FL 32611-8526, USA
FEATURES             Location/Qualifiers
     source          1..1302
                     /organism="Selenipedium aequinoctiale"
                     /organelle="plastid:chloroplast"
                     /mol_type="genomic DNA"
                     /specimen_voucher="FLAS:Blanco 2475"
                     /db_xref="taxon:256374"
     gene            <1..>1302
                     /gene="matK"
     CDS             <1..>1302
                     /gene="matK"
                     /codon_start=1
                     /transl_table=11
                     /product="maturase K"
                     /protein_id="ACC99456.1"
                     /db_xref="GI:186972395"
                     /translation="IFYEPVEIFGYDNKSSLVLVKRLITRMYQQNFLISSVNDSNQKG
                     FWGHKHFFSSHFSSQMVSEGFGVILEIPFSSQLVSSLEEKKIPKYQNLRSIHSIFPFL
                     EDKFLHLNYVSDLLIPHPIHLEILVQILQCRIKDVPSLHLLRLLFHEYHNLNSLITSK
                     KFIYAFSKRKKRFLWLLYNSYVYECEYLFQFLRKQSSYLRSTSSGVFLERTHLYVKIE
                     HLLVVCCNSFQRILCFLKDPFMHYVRYQGKAILASKGTLILMKKWKFHLVNFWQSYFH
                     FWSQPYRIHIKQLSNYSFSFLGYFSSVLENHLVVRNQMLENSFIINLLTKKFDTIAPV
                     ISLIGSLSKAQFCTVLGHPISKPIWTDFSDSDILDRFCRICRNLCRYHSGSSKKQVLY
                     RIKYILRLSCARTLARKHKSTVRTFMRRLGSGLLEEFFMEEE"
ORIGIN      
        1 attttttacg aacctgtgga aatttttggt tatgacaata aatctagttt agtacttgtg
       61 aaacgtttaa ttactcgaat gtatcaacag aattttttga tttcttcggt taatgattct
      121 aaccaaaaag gattttgggg gcacaagcat tttttttctt ctcatttttc ttctcaaatg
      181 gtatcagaag gttttggagt cattctggaa attccattct cgtcgcaatt agtatcttct
      241 cttgaagaaa aaaaaatacc aaaatatcag aatttacgat ctattcattc aatatttccc
      301 tttttagaag acaaattttt acatttgaat tatgtgtcag atctactaat accccatccc
      361 atccatctgg aaatcttggt tcaaatcctt caatgccgga tcaaggatgt tccttctttg
      421 catttattgc gattgctttt ccacgaatat cataatttga atagtctcat tacttcaaag
      481 aaattcattt acgccttttc aaaaagaaag aaaagattcc tttggttact atataattct
      541 tatgtatatg aatgcgaata tctattccag tttcttcgta aacagtcttc ttatttacga
      601 tcaacatctt ctggagtctt tcttgagcga acacatttat atgtaaaaat agaacatctt
      661 ctagtagtgt gttgtaattc ttttcagagg atcctatgct ttctcaagga tcctttcatg
      721 cattatgttc gatatcaagg aaaagcaatt ctggcttcaa agggaactct tattctgatg
      781 aagaaatgga aatttcatct tgtgaatttt tggcaatctt attttcactt ttggtctcaa
      841 ccgtatagga ttcatataaa gcaattatcc aactattcct tctcttttct ggggtatttt
      901 tcaagtgtac tagaaaatca tttggtagta agaaatcaaa tgctagagaa ttcatttata
      961 ataaatcttc tgactaagaa attcgatacc atagccccag ttatttctct tattggatca
     1021 ttgtcgaaag ctcaattttg tactgtattg ggtcatccta ttagtaaacc gatctggacc
     1081 gatttctcgg attctgatat tcttgatcga ttttgccgga tatgtagaaa tctttgtcgt
     1141 tatcacagcg gatcctcaaa aaaacaggtt ttgtatcgta taaaatatat acttcgactt
     1201 tcgtgtgcta gaactttggc acggaaacat aaaagtacag tacgcacttt tatgcgaaga
     1261 ttaggttcgg gattattaga agaattcttt atggaagaag aa
//

"""