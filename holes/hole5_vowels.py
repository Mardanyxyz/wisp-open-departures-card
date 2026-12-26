s = "bytes are strokes on the links"
print(sum(c in "aeiou" for c in s))
print({v: s.count(v) for v in "aeiou"})
