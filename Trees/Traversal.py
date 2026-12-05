class TreeNode():
    def __init__(self, val=0, left=None, right=None):
        self.val=val
        self.left=left
        self.right=right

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

def inorder(root, ans):
    if root is None:
        return 
    inorder(root.left, ans)
    ans.append(root.val)
    inorder(root.right, ans)

def preorder(root, ans):
    if root is None:
        return
    ans.append(root.val)
    preorder(root.left, ans)
    preorder(root.right, ans)

def postorder(root, ans):
    if root is None:
        return
    postorder(root.left, ans)
    postorder(root.right, ans)
    ans.append(root.val)


arr = [1, 2, 4, -1, -1, 5, -1, -1, 3, -1, -1]
inarr=[]
prearr=[]
postarr=[]

root=build(arr)

inorder(root, inarr)
preorder(root, prearr)
postorder(root, postarr)

print("Inorder: ", inarr)
print("Preorder: ", prearr)
print("Postorder: ", postarr)
