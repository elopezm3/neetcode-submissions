class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        courses_graph = defaultdict(list)

        visiting = set()
        done = set()

        for c in prerequisites:
            courses_graph[c[1]].append(c[0])
        
        def dfs(course):
            if course in visiting:
                return False
            if course in done:
                return True
            visiting.add(course)
            for nxt in courses_graph[course]:
                if not dfs(nxt):
                    return False
            visiting.remove(course)
            done.add(course)
            return True

        for c in range(numCourses):
            if not dfs(c):
                return False
        return True