class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        out = [0] * len(temperatures)
        # print(out)

        stack = []

        for ind, i in enumerate(temperatures):
            # print(ind, i)
            if i == 0:
                stack.append((ind, i))
            else:
                if temperatures[ind-1] < temperatures[ind]:
                    # print('here', len(stack) > 0 and stack[-1][1] < i)
                    while len(stack) > 0 and stack[-1][1] < i:
                        t = stack.pop()
                        out[t[0]] = ind - t[0]
                stack.append((ind, i))
            # print()
        return out