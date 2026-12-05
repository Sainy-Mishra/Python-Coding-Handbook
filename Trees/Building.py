class TreeNode():
    def __init__(self, val=0, left=None, right=None):
        self.val=val
        self.left=left
        self.right=right

# def buildTree():
#     val=int(input())
#     if val==-1:
#         return None

#     root=TreeNode(val)
#     root.left=buildTree()
#     root.right=buildTree()

#     return root

idx=-1
def build(arr):
    global idx
    idx+=1
    if(arr[idx]==-1):
        return None

    root=TreeNode(arr[idx])
    root.left=build(arr)
    root.right=build(arr)

    return root

arr = [1, 2, -1, -1, 3, 4, -1, -1, -1]
root=build(arr)
print(root.val)
print(root.left.left)