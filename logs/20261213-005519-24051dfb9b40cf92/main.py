def process_scores(data): 
    if not data:
      return (0.0 ,[])
    totalsc=sum(score for name,score in data)
    avsc= round(totalsc /len(data),2)
    ds=sorted([name for name,score in data if score >=avsc])
    return (avsc,ds)
data = eval(input())
x=process_scores(data)
print(str(x).replace("'",'"'))
