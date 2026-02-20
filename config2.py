def normalize(word):
    result = ""
    for ch in word:
        if ('a' <= ch <= 'z') or ('A' <= ch <= 'Z') or ch == "'":
            result += ch.lower()
    return result

def similar(a, b):

    if len(a) == 1 or len(b) == 1:
        return False

    if len(a) == len(b):
        diff = 0
        for i in range(len(a)):
            if a[i] != b[i]:
                diff += 1
        return diff == 1

    if abs(len(a) - len(b)) == 1:
        if len(a) < len(b):
            short = a
            long = b
        else:
            short = b
            long = a

        if long == short + "e" or long == short + "s":
            return True

    return False

K = int(input())

words = []

while True:
    line = input()
    if line == "":
        break

    parts = line.split()
    for p in parts:
        w = normalize(p)
        if w != "":
            words.append(w)

unique = list(set(words))

graph = {}
for w in unique:
    graph[w] = []

for i in range(len(unique)):
    for j in range(i + 1, len(unique)):
        if similar(unique[i], unique[j]):
            graph[unique[i]].append(unique[j])
            graph[unique[j]].append(unique[i])

visited = set()
word_to_group = {}
groups = []

for w in unique:
    if w in visited:
        continue

    stack = [w]
    group = []

    while stack:
        cur = stack.pop()
        if cur in visited:
            continue

        visited.add(cur)
        group.append(cur)

        for neighbor in graph[cur]:
            if neighbor not in visited:
                stack.append(neighbor)

    groups.append(group)

rep_map = {}
for group in groups:
    rep = min(group)
    for w in group:
        rep_map[w] = rep

freq = {}

for i in range(len(words)):
    w = words[i]

    if w not in rep_map:
        continue

    rep = rep_map[w]

    left = max(0, i - K)
    right = min(len(words) - 1, i + K)

    found = False

    for j in range(left, right + 1):
        if j == i:
            continue

        if words[j] in rep_map and rep_map[words[j]] == rep:
            found = True
            break

    if found:
        if rep not in freq:
            freq[rep] = 0
        freq[rep] += 1

result = []

for rep in freq:
    if freq[rep] > 0:
        result.append((rep, freq[rep]))

result.sort(key=lambda x: (-x[1], x[0]))

for rep, count in result:
    print(rep + ": " + str(count))