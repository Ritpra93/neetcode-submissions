class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        '''
        #just need to return a bool
        #brute force is loop through twice?
        #need bfs
        #cycle detection
        graph = {i: [] for i in range(numCourses)}
        for courses, prereqs in prerequisites:
            graph[courses].append(prereqs)
        #prerequisites = [[1, 0], [2, 0]]
        #becomes {0:, 1: [], 2: []}

        #where courses in the dfs path exist
        visiting = set()
    
        def dfs(courses):
            if courses in visiting:
                #we know there is a cycle
                return False
            if graph[courses] == []:
                return True 
                #everything is mapped with prereqs
            visiting.add(courses) #add first in dfs
            for prereqs in graph[courses]:
                if not dfs(prereqs):
                    return False
            visiting.remove(courses)
            graph[courses] = []
            return True
            
        for current_course in range(numCourses):
            if not dfs(current_course):
                return False
        return True
        '''
        #kahns algo remove courses with no remaining prereqs
        #use indegree for this
        #similar to what we did for dfs
        #creates adj list
        indegree = [0] * numCourses
        graph = [[] for i in range(numCourses)]
        for source, destination in prerequisites:
            indegree[destination] += 1
            graph[source].append(destination)

        queue = deque() #always make this deque
        for course in range(numCourses):
            if indegree[course] == 0:
                queue.append(course)

        finished = 0
        while queue:
            removed = queue.popleft()
            finished +=1
            for neighbors in graph[removed]:
                indegree[neighbors] -=1
                if indegree[neighbors] == 0:
                    queue.append(neighbors)
            
        return finished == numCourses

 

             



                
                
            




        
    