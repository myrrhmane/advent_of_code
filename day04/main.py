

barcodes = open("day04/input.txt").read().split("\n")
# barcodes = ["".join([barcode for barcode in barcodes])] #for part 2

total_score = 0

for barcode in barcodes:
    score = len(barcode)
    for length in range(1,len(barcode)):
        barcode_padded = barcode
        while len(barcode_padded) % length != 0:
            barcode_padded += "?"
        num = (len(barcode_padded) // length)
        slices = [barcode_padded[i:i + length] for i in range(0, len(barcode_padded), length)]
        if length % 250 == 0:
            print(length,len(barcode))
        #print(length,len(barcode))
        #iterate through length
        #if all slices match (or any are equal to ?)
        #then this is a valid length
        #if any do not match, then skip
        valid = True
        for l in range(length):
            chars = ""
            for s in range(len(slices)):
                if slices[s][l] != "?":
                    chars += slices[s][l]

            #print("\t",l,chars)

            if len(set(list(chars))) > 1:
                valid = False
        if valid and length < score:
            score = length
            # print("\t",length)

    print(barcode, score)
    total_score += score

print(total_score)