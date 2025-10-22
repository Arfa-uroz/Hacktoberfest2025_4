def dfs(u, graph, vis, rec, ans):
    # Mark the node as visited and part of the current recursion stack
    vis[u] = rec[u] = 1

    for v in range(26):
        if graph[u][v]:
            if not vis[v]:
                # Recurse and check for cycle
                if not dfs(v, graph, vis, rec, ans):
                    return False
            elif rec[v]:
                # A cycle is detected
                return False

    # Add character after visiting dependencies
    ans.append(chr(ord('a') + u))
    rec[u] = 0  # Remove from recursion stack
    return True

def findOrder(words):
    # 26x26 adjacency matrix
    graph = [[0 for _ in range(26)] for _ in range(26)]
    exist = [0] * 26
    vis = [0] * 26
    rec = [0] * 26
    ans = []

    # Step 1: Mark all characters that appear
    for word in words:
        for ch in word:
            exist[ord(ch) - ord('a')] = 1

    # Step 2: Build graph
    for i in range(len(words) - 1):
        a, b = words[i], words[i + 1]
        n, m = len(a), len(b)
        ind = 0

        while ind < n and ind < m and a[ind] == b[ind]:
            ind += 1

        if ind != n and ind == m:
            return ""  # Invalid case

        if ind < n and ind < m:
            graph[ord(a[ind]) - ord('a')][ord(b[ind]) - ord('a')] = 1

    # Step 3: DFS
    for i in range(26):
        if exist[i] and not vis[i]:
            if not dfs(i, graph, vis, rec, ans):
                return ""

    return ''.join(reversed(ans))


# Driver code
words = ["baa", "abcd", "abca", "cab", "cad"]
order = findOrder(words)

if not order:
    print("No Ordering Possible")
else:
    print(order)
