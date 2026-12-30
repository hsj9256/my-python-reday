records=[]
balance=10000
total_income=0
total_expense=0

while True:
   kind=input("수입인요,지출인요?")
   if kind=="q":
       break
   if kind!="수입" and kind!="지출":
       print("수입 또는 지출만 입력해주세요.")
       continue 
   item=input("내용을 입력하셔요(예:점심,월급):")

   try:
       amount=int(input("금액을 입력하세요(숫자만):"))
   except ValueError:
       print("금액은 숫자만 입력해주세요.")
       continue
   
   print(f"[{kind}] {item}: {amount}원")
   if kind=="수입":
       balance=balance+amount
       total_income+=amount
       records.append(f"[수입] {item}: +{amount}원")
       print(f"수입반영! 현재 잔액:{balance}원")
   elif kind=="지출":
       balance=balance-amount
       total_expense +=amount
       records.append(f"[지출] {item}: -{amount}원")
       print(f"지출반영! 현재 잔액:{balance}원")
   else:
        print("수입 또는 지출만 입력해주세요.")

print("\n--- 기록된 내역 ---")
for r in records:
    print(r) 
print(F"최종잔액 : {balance}원 ")
print("-----------------")
print(f"총수입: +{total_income}원")
print(f"총지출: -{total_expense}원")
print(f"최종잔액: {balance}원")
