# Chris Chen
# CS302 – Program 5
# BST sorted by username. Supports insert, retrieve, display, and remove
# (including IOS for two-child removal). Stores SocialMedia objects in Nodes.
from node import Node

class bst:
    
    def __init__(self):
        self._root = None
    
    #insert wrapper
    def insert(self, class_obj):
        root = self._root
        self._root = self._insert(root, class_obj)
    
    #insert function inserts based on username
    def _insert(self, root, class_obj):
        
        if root == None:
            return Node(class_obj)
        
        if root.get_data()._username > class_obj._username:
            root._left = self._insert(root.get_left(), class_obj)
            
        elif root.get_data()._username <= class_obj._username:
            root._right = self._insert(root.get_right(), class_obj)
        
        #return root each time at the end so that we can catch the updated tree
        return root
    
    def display(self):
        root = self._root
        self._display(root)
        
    #display_all function
    
    def _display(self, root):
        if root == None:
            return root
        
        self._display(root.get_left())
        
        root.get_data().display()
        
        self._display(root.get_right())
        
        return root
    
    
    def retrieve(self, username_input):
        
        root = self._root
        return self._retrieve(root, username_input)
        
        #retrieve function is based on username and it returns the entire object inside of that node
    def _retrieve(self, root, username_input):
        
        if root == None:
            return root
        
        if root.get_data()._username == username_input:
            return root.get_data()
        
        found_left = self._retrieve(root.get_left(), username_input)
        if found_left is not None:
            return found_left

        return self._retrieve(root.get_right(), username_input)
    
    def remove(self, username_input):
        root = self._root
        self._root = self._remove(root, username_input)
        
    #remove based on username go left or right till match
    def _remove(self, root, username_input):
        
        if root == None:
            return root
        
        if(root.get_data()._username > username_input):
        
            root._left = self._remove(root.get_left(), username_input)

        elif(root.get_data()._username < username_input):
            
            root._right = self._remove(root.get_right(), username_input)
        
        elif root.get_data()._username == username_input:
            
            if root.get_left() == None and root.get_right() == None:
                root = None
                
            elif root.get_left() != None and root.get_right() == None:
                root = root.get_left()
                
            elif root.get_left() == None and root.get_right() != None:
                root = root.get_right()
                
            else:
                ios_data = self._ios(root.get_right())
                root._data = ios_data
                root._right = self._remove(root.get_right(), ios_data._username)
                
        return root
        
    #ios function to get ios of the match nodes with two children
    def _ios(self, root):
    
        if root.get_left() == None:
            return root.get_data()
    
        return self._ios(root.get_left())


    

            
        
            

    


