
fruit="사과"
price=2500
count=3
total=pricr*count
print(f"{fruit}{count}개 총액:{total}원")
if total>=5000:
  print("배송비 무료")
else:
  print("배송비 추가")
for i in range(1,count+1):
  print(f"{i}번째 {fruit}포장완료")
  
