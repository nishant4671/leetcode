class Solution:
    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))
        size = [1]*n
        def find(x):
            while parent[x]!=x:
                parent[x]=parent[parent[x]]
                x=parent[x]
            return x
        def union(a,b):
            ra, rb = find(a), find(b)
            if ra==rb: return
            if size[ra]<size[rb]:
                ra, rb = rb, ra
            parent[rb]=ra
            size[ra]+=size[rb]
        res=[]
        for u,v in requests:
            ru, rv = find(u), find(v)
            if ru==rv:
                res.append(True)
                continue
            ok=True
            for x,y in restrictions:
                rx, ry = find(x), find(y)
                if (ru==rx and rv==ry) or (ru==ry and rv==rx):
                    ok=False
                    break
            if ok:
                union(ru, rv)
                res.append(True)
            else:
                res.append(False)
        return res