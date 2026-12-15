def process_scores(data): 
    if not data:
      return (0.0 ,[])
    totalsc=sum(score for name,score in data)
    avsc= round(totalsc /len(data),2)
    ds=sorted([f'""{name.strip(chr(34))}""' for name,score in data if score >=avsc])
  
    return (avsc,ds)

data = eval(input())
print(process_scores(data))