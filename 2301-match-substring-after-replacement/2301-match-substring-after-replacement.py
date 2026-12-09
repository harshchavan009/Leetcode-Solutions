
class Solution:
    def matchReplacement(self, s, sub, mappings):

        # Store allowed replacements
        replace = {}

        for old, new in mappings:
            if old not in replace:
                replace[old] = set()

            replace[old].add(new)

        n = len(s)
        m = len(sub)

        # Check every possible substring
        for i in range(n - m + 1):
            match = True

            for j in range(m):
                original = sub[j]
                current = s[i + j]

                # Check exact match or valid replacement
                if current != original:
                    if original not in replace or current not in replace[original]:
                        match = False
                        break

            if match:
                return True

        return False
