class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        c={}
        for i in range(numCourses):
            c[i]=[]
        
        for crs, prereq in prerequisites:
            c[crs].append(prereq)
        
        visit=set()
        cycle=set()
        output=[]

        def dfs(crs):
            if crs in cycle:
                return False
            if crs in visit:
                return True
            
            cycle.add(crs)

            for i in c[crs]:
                if not dfs(i):
                    return False
            cycle.remove(crs)
            visit.add(crs)
            output.append(crs)   
            return True
        for i in range(numCourses):
            if not dfs(i):
                return []
        return output     