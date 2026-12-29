class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda i:i[0])
        output=[intervals[0]]

        for start,end in intervals:
            lastend=output[-1][1]

            if lastend>=start:
                lastend=max(lastend,end)
                output[-1][1]=lastend
            else:
                output.append([start,end])
        return output

        