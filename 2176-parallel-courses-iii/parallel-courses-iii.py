class Solution:
    def minimumTime(self, n: int, relations: List[List[int]], time: List[int]) -> int:
        graph = defaultdict(list)
        indegree = [0] * (n+1)

        #Build graph
        for prev, nxt in relations:
            graph[prev].append(nxt)
            indegree[nxt] += 1
        
        #earliestFinish[i] = earliest month when course i can be complted.
        earliestFinish = [0] * (n+1)

        queue= deque()

        #Courses with no prereq can start immediately
        for course in range(1,n+1):
            if indegree[course] == 0:
                queue.append(course)
                earliestFinish[course] = time[course - 1]
        
        #Topological BFS
        while queue:
            course = queue.popleft()

            for nextCourse in graph[course]:
                #nextCourse can start only after all prereq finish
                earliestFinish[nextCourse] = max(earliestFinish[nextCourse], earliestFinish[course]+ time[nextCourse -1])
                
                indegree[nextCourse] -=1

                if indegree[nextCourse] == 0:
                    queue.append(nextCourse)

        return max(earliestFinish)
        