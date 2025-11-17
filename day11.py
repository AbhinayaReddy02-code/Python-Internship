#creating a node in a tree
# class node:
#     def __init__(self, root):
#         self.data = root
#         self.left = None
#         self.right = None
#inorder traversal
# def inorder(root):
#     if root == None:
#         return
#     inorder(root.left)
#     print(root.data, end="")
#     inorder(root.right)
#Preorder traversal
# def preorder(root):
#     if root == None:
#         return
#     print(root.data, end="")
#     preorder(root.left)
#     preorder(root.right)
#Postorder traversal
# def postorder(root):
#     if root == None:
#         return
#     postorder(root.left)
#     postorder(root.right)
#     print(root.data, end="")
# root = node(10)
# root.left = node(5)
# root.right = node(20)
# root.left.left = node(2)
# root.left.right = node(8)
# root.right.left=node(15)
# root.right.right = node(25)
# root.left.left.left = node(4)
# print(inorder(root))
# print(preorder(root))
# print(preorder(root))




#level order traversal
def levelorder(root):
    q = []
    q.append(root)
    while len(q) != 0:
        root = q.pop(0)
        print(root.data, end="")
        if root.left is not None:
            q.append(root.left)
        if root.right is not None:
            q.append(root.right)
print(levelorder(root))



 #sum of even nodes
def postorder(root):
    if root==None:
        return 
    postorder(root.left)
    postorder(root.right)
    print(root.data,end=" ")
def sum_of_nodes(root):
    if root is None:
        return 0
    return root.data + sum_of_nodes(root.left)+sum_of_nodes(root.right)



def sum_of_even_nodes(root):
    if root is None:
        return 0
    current=root.data if root.data %2==0 else 0
    return current + sum_of_even_nodes(root.left) + sum_of_even_nodes(root.right)
sum_of_even_nodes(root)

            
        




