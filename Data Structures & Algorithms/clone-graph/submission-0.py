"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node == None:
            return None
        d = {}
        def dfs(node,newnode):
            for item in node.neighbors:
                if item in d:
                    newnode.neighbors.append(d[item])
                else:
                    temp = Node(item.val)
                    d[item] = temp
                    print(temp.val)
                    newnode.neighbors.append(temp)
                    dfs(item,temp)
        newnode = Node(node.val)
        print(node.val)
        d[node] = newnode
        dfs(node,newnode)
        return newnode
