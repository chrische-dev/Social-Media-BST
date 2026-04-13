# Chris Chen
# CS302 – Program 5
# Simple Node class used by the BST. Holds one SocialMedia object and pointers.

class Node:
    
    def __init__(self, class_obj):
        self._data = class_obj
        self._left = None
        self._right = None
    
    #data, left, and right, are protected so we have functions to return them
    def get_data(self):
        return self._data
        
        
    def get_left(self):
        return self._left
        
        
    def get_right(self):
        return self._right
        
    
    