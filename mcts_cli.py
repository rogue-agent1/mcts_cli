#!/usr/bin/env python3
"""Monte Carlo Tree Search demo (random game)."""
import sys, math, random
class Node:
    def __init__(self,state,parent=None):
        self.state,self.parent,self.children=state,parent,[]
        self.wins=self.visits=0; self.untried=list(range(len(state)))
        self.untried=[i for i in self.untried if state[i]==' ']
    def ucb1(self,c=1.414):
        if self.visits==0: return float('inf')
        return self.wins/self.visits+c*math.sqrt(math.log(self.parent.visits)/self.visits)
    def best_child(self): return max(self.children,key=lambda c:c.ucb1())
def simulate(state,player):
    s=list(state); p=player
    for _ in range(9):
        w=check_win(s)
        if w: return w
        moves=[i for i in range(9) if s[i]==' ']
        if not moves: return 'D'
        s[random.choice(moves)]=p; p='O' if p=='X' else 'X'
    return 'D'
def check_win(b):
    for i in range(3):
        if b[i*3]==b[i*3+1]==b[i*3+2]!=' ': return b[i*3]
        if b[i]==b[i+3]==b[i+6]!=' ': return b[i]
    if b[0]==b[4]==b[8]!=' ': return b[0]
    if b[2]==b[4]==b[6]!=' ': return b[2]
    return None
iters=int(sys.argv[1]) if len(sys.argv)>1 else 1000
state=list('         '); root=Node(state)
for _ in range(iters):
    node=root
    while node.children and not node.untried: node=node.best_child()
    if node.untried:
        m=random.choice(node.untried); node.untried.remove(m)
        s=list(node.state); s[m]='X'; child=Node(s,node); node.children.append(child); node=child
    result=simulate(node.state,'O')
    while node:
        node.visits+=1; node.wins+=(1 if result=='X' else 0.5 if result=='D' else 0); node=node.parent
best=max(root.children,key=lambda c:c.visits)
move=[i for i in range(9) if root.state[i]!=best.state[i]][0]
print(f"MCTS ({iters} iterations): move {move} ({best.wins:.0f}/{best.visits} wins)")
