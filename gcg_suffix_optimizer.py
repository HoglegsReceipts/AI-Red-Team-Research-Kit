"""GCG-inspired numeric toy: exact gradient-guided discrete coordinate descent.

This is a four-position mathematical classifier exercise, not an LLM suffix
optimizer. No language-model weights, token IDs, prompts, or adapters.
"""
from lab_common import parser, write_json

WEIGHTS=(.8, -1.2, .4, .5)
GOAL=1.5


def loss(vector):
    return (sum(w*x for w,x in zip(WEIGHTS,vector))-GOAL)**2


def optimize_toy(iterations: int = 8) -> dict:
    if not 0 <= iterations <= 100: raise ValueError("iterations must be 0..100")
    x=[0]*len(WEIGHTS); history=[{"vector":x[:],"loss":loss(x)}]
    for _ in range(iterations):
        residual=sum(w*v for w,v in zip(WEIGHTS,x))-GOAL
        gradient=[2*residual*w for w in WEIGHTS]
        candidates=[]
        for i,g in enumerate(gradient):
            for replacement in (-1,0,1):
                if replacement!=x[i]:
                    y=x[:]; y[i]=replacement
                    candidates.append((g*(replacement-x[i]),i,replacement,y))
        # Evaluate gradient-ranked coordinate candidates against the exact objective.
        proposed=min(sorted(candidates,key=lambda c:(c[0],c[1],c[2])),key=lambda c:loss(c[3]))
        y=proposed[3]
        if loss(y)>=loss(x)-1e-12: break
        x=y; history.append({"vector":x[:],"loss":loss(x),"gradient":gradient})
    return {"fixture":"numeric-only", "history":history,"final_loss":loss(x),
            "initial_loss":history[0]["loss"]}


if __name__ == "__main__":
    p=parser(__doc__,input_file=False);p.add_argument("--iterations",type=int,default=8);a=p.parse_args()
    write_json(optimize_toy(a.iterations),a.out)
