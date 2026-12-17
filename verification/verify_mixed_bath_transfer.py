"""Numerical regression of the mixed-bath transfer; proof is analytical."""
import numpy as np

I = np.eye(2)
X, Y, Z = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1,-1])
Q = np.array([I, 1j*X, 1j*Y, 1j*Z])
J = np.diag([7,3,3,3])/16
D = np.diag(np.sqrt(J.diagonal()))

def close(a,b):
    np.testing.assert_allclose(a,b,atol=2e-10,rtol=2e-10)

def proj(v):
    return np.outer(v,v.conj())

def choiv(k):
    return k.T.flatten()/np.sqrt(2)

def check_mixed_bath_transfer():
    K = [(int(e == p)*I-1j*np.sqrt(3)*np.outer(I[:,p],I[:,e])) /
         (2*np.sqrt(2)) for e in range(2) for p in range(2)]
    close(sum(k.conj().T@k for k in K),I)
    C = np.column_stack([choiv(k) for k in K])
    B = np.column_stack([choiv(q) for q in Q])
    close(B.conj().T@C@C.conj().T@B,J)
    V = np.linalg.solve(D,B.conj().T@C)
    close(V@V.conj().T,np.eye(4))

    def score(effects,corrections):
        close(sum(effects),np.eye(4))
        direct,result=0.,np.zeros((4,4),complex)
        for e,r in zip(effects,corrections):
            close(r.conj().T@r,I)
            n=e/3+np.eye(4)/6
            v=np.array([np.trace(r@k)/2 for k in K])
            direct+=(v.conj()@n@v).real
            op=np.kron(I,r)
            result+=op@C@n.T@C.conj().T@op.conj().T
        close(direct,(choiv(I).conj()@result@choiv(I)).real)
        close(np.trace(result),1)
        close(np.trace(result.reshape(2,2,2,2),axis1=1,axis2=3),I/2)
        return direct

    H=np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])/2
    effects,corrections=[],[]
    for w in H.T:
        a=proj(w)
        _,vectors=np.linalg.eigh(D@a@D/3+J/6)
        u=sum(t*q for t,q in zip(vectors[:,-1],Q))
        corrections.append(u.conj().T)
        effects.append((V.conj().T@a@V).T)
    unrestricted=score(effects,corrections)
    close(unrestricted,(6+np.sqrt(8))/16)
    rng=np.random.default_rng(20261217)
    for _ in range(100):
        u,_=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))
        ss=abs(u[0,:])**2
        expected=(8+4*ss+np.sqrt(16*ss**2+64*ss+1))/96
        actual=[np.linalg.eigvalsh(D@proj(w)@D/3+J/6)[-1] for w in u.T]
        close(actual,expected)
        assert sum(actual)<=unrestricted+2e-10

    effects,corrections,clean=[],[],0.
    for e in I.T:
        for p in ((I[:,0]+I[:,1])/np.sqrt(2),(I[:,0]-I[:,1])/np.sqrt(2)):
            w=np.kron(e,p)
            effects.append(proj(w))
            k=sum(t.conjugate()*ki for t,ki in zip(w,K))
            clean+=np.linalg.svd(k,compute_uv=False).sum()**2/4
            t=np.array([np.trace(q@k)/2 for q in Q])
            h=proj(t.conj())/3+J/6
            vals,vectors=np.linalg.eigh(h.real)
            q=vectors[:,-1]
            r=sum(ti*qi for ti,qi in zip(q,Q))
            corrections.append(r)
            dual=r.conj().T@sum(ti*qi for ti,qi in zip(h@q,Q))
            close(dual,dual.conj().T)
            close(np.trace(dual)/2,vals[-1])
            slack=np.array([[np.trace(qi.conj().T@qj@dual)/2 for qj in Q] for qi in Q])-h
            assert min(np.linalg.eigvalsh(slack))>-2e-10
            close(slack@q,0)
    fixed=score(effects,corrections)
    close(fixed,.4931258928659489)
    close(clean,3/4)
    genie=clean/3+2/3*J[0,0]
    close(genie,13/24)

    a,b,h=1/3,272/1000,(213-71j)/1000
    m=np.array([[a,h,h,0],[h.conjugate(),a,b,h.conjugate()],
                [h.conjugate(),b,a,h.conjugate()],[0,h,h,a]])
    effects,corrections=[],[]
    for theta in np.arange(3)*2*np.pi/3:
        d=np.diag([1,np.exp(-1j*theta),np.exp(1j*theta),1])
        effects.append((999/1000)*d@m@d.conj().T+np.eye(4)/4000)
        corrections.append((13*I+7j*(np.cos(theta)*X+np.sin(theta)*Y))/np.sqrt(218))
    effects.append(np.eye(4)/4000)
    corrections.append(I)
    for e in effects:
        assert min(np.linalg.eigvalsh(e))>0
        assert min(np.linalg.eigvalsh(e.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)))>0
    separable=score(effects,corrections)
    close(separable,370020371/872000000+19363617*np.sqrt(3)/436000000)
    assert separable>.5
    print(f"Mixed bath transfer: Z/X={fixed:.15f}, genie={genie:.15f}, unrestricted={unrestricted:.15f}, separable={separable:.15f}")

if __name__=="__main__":
    check_mixed_bath_transfer()
    print("PASS. Numerical transfer regression; exact claims follow from the proofs.")
