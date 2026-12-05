def swap(self,node):
    if(node==None):
        return
    self.swap(node.left)
    self.swap(node.right)
    temp=0
    temp=node.left
    node.left=node.right
    node.right=temp


def invertTree(self, root):
    self.swap(root)
    return root