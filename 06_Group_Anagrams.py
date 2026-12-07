from collections import defaultdict

def anagram(grou_p):
    lis_t = defaultdict(list)
    for va_l in grou_p:
        sorting = " ".join(sorted(va_l))
        lis_t[sorting].append(va_l)
    return lis_t.values()
gp = ["tea", "eat", "bat", "ate", "arc", "car", "men", "rabbit", "sun", "rain"]
print(anagram(gp))
