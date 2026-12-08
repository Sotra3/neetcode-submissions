class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        for letter in s:
            if letter=='{' or letter=='[' or letter=='(':
                stack.append(letter)
            else:
                if len(stack)==0:
                    return False
                opened=stack.pop()
                match letter:
                    case ']':
                        if opened!='[':
                            return False
                    case '}':
                        if opened!='{':
                            return False
                    case ')':
                        if opened!='(':
                            return False
        if len(stack)!=0:
            return False
        return True