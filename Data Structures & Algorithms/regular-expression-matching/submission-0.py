class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        cache = {}
        len_s, len_p = len(s), len(p)
        def dfs(i, j):
            if j >= len_p:
                return i >= len_s
            if (i, j) in cache:
                return cache[(i, j)]
            match = i < len_s and (s[i] == p[j] or p[j] == '.')
            if j + 1 < len_p and p[j + 1] == '*':
                # 分支 A：把 "p[j]*" 当成 0 个字符直接跳过 -> dfs(i, j + 2)
                # 分支 B：当前字符 match 成立时，吃掉 s[i] 并保留 '*' 继续匹配 -> dfs(i + 1, j)
                res = dfs(i, j + 2) or (match and dfs(i + 1, j))
            else:
                # 普通单字符匹配：必须当前 match 成立，且双方同时往后走一步
                res = match and dfs(i + 1, j + 1)
            cache[(i, j)] = res
            return res
        return dfs(0, 0)
            