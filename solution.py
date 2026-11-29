def busiest_window(deliveries: list[int], k: int) -> int:
    s= sum(deliveries[:k])
    ans=s

    for i in range(k,len(deliveries)):
        s+=deliveries[i]-deliveries[i-k]
        ans=max(ans,s)
    return ans
   
