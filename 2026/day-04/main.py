from math import ceil

def merge(s1, s2):
    s = list(s1 if len(s1) > len(s2) else s2)
    for i in range(min(len(s1), len(s2))):
        if s1[i] == '?' and s2[i] != '?':
            s[i] = s2[i]
        elif s2[i] == '?' and s1[i] != '?' or (s1[i] == s2[i]):
            s[i] = s1[i]
        else:
            return -1
    return ''.join(s)


def test_barcode(barcode):
    min_length = len(barcode)
    for test_length in range(1, len(barcode)):
        repeat_pattern = barcode[:test_length]
        follow = barcode[test_length:]
        for k in range(0, ceil(len(follow) / len(repeat_pattern))):
            merged = merge(repeat_pattern, follow[k*len(repeat_pattern):(k + 1) * len(repeat_pattern)])
            if merged == -1:
                break
            else:
                repeat_pattern = merged
        if merged != -1:
            return test_length
    return min_length

barcodes = [b.strip() for b in open('input').readlines()]
long_barcode = ''.join(barcodes)

part1 = sum(test_barcode(barcode) for barcode in barcodes)
part2 = test_barcode(long_barcode)
print(part1, part2)
