
#2027년 새해 해돋이 등반 통합 관리 프로그렘(전주근교)
places={
  "1":{
    "name": "완주 모악산(전주 근교 대표 명산)",
    "course":"구이 주차장 → 대원사 →수왕사 →정상 (편도 약 1시간 30/난이도 중)"
    "tip":"전주 시내에서 가장 가깝고 해돋이 인파가 많아 새벽 5시 이전 출발 추천!"
    "votes":0
  }
  "2": {
    "name": "완주 대둔산(기암 괴석과 구름다리 일출)"
    "course":"주차장 → 케이블카(새벽운행 확인)또는 등산로 →금강구름다리 →마천대(정상/일출)→원점회귀 하산 (왕복1시간30분/난이도 중상)"
    "tip":"웅장한 바위 능서위로 떠오르는 해가 장광이며 아이젠 착용 필수"
    "votes":0
}
  "3":{
    "name":"진안마이산 (신비로운 암마이봉과 운해)"
    "course":"북부 주차장→천왕문→화엄굴→암마이봉 전망대 (편도 약 50분/난이도 하)"
    "tip":"비교적 코스가 짧아 초보자도 부담 없으면 새멱 안개와 어우러진 일출이 명품!"
    "votes":0
}
  "4":{
    "name":"부안 변산반도 솔섬 채석강 (서해안 해넘이,해돋이 명소)"
    "course":"주차장"→해안산책로 테크길(도보약 15분/난이도 최하-트레킹)"
    "tip":"등산이 부담스러운 멤버에게 최고! 산 능선 너머로 뜨는 바다 일출 감상 가능"
    "votes":0
}
}
participants = []  # 참여 인원 저장 리스트
def show_places():
    print("\n================ [ 2027 전주 근교 해돋이 후보지 4선 ] ================")
    for key,info in places, items():
      print(f"{key}.{info['course']}")(현재득표:{info['votes']}표)")
      print(f"🥾 추천 코스: {info['course']}")
      print(f"   💡 꿀팁: {info['tip']}\n")
def vote_and_join():
    name=input("참여자 이름을 입력하셔요").strip()
    if not name:
      print("이름을 정확히 입력해 주셔요")
      return

show_places()
choice=input("원하는 해돋이 장소 번호(1-4)들 선택하셔요").strip()

if choice in places:
  places[choice]["votes"]+=1
  particpants.append ({"name":name,"choice":places[choice]['name']})
  print(f"\n✅ [{name}]님 참여 등록 및 '{places[choice]['name']}' 투표 완료!")
else:
  print("1번부터 4번사이의 번호만 입력하셔요")

def show_summary():
  print("\n================ [ 2027 해돋이 모임 중간 집계 결과 ] ================")
    print(f"👥 총 참여 인원: {len(participants)}명")
    if participants:
      for idx,p in enumerate(participants,1):
        print(f"{idx}.{p['name']}→{p['choice']})
  else:
    print("  (아직 등록된 참여자가 없습니다.)")

    print("\n📊 장소별 투표 현황:")
    sorted_places = sorted(places.values(), key=lambda x: x["votes"], reverse=True)
    for rank, info in enumerate(sorted_places, 1):
        print(f"  {rank}위: {info['name']} - {info['votes']}표")

    if participants:
        top_place = sorted_places[0]
        print(f"\n🏆 현재 1위 후보지 [{top_place['name']}] 등반 코스 안내:")
        print(f"   👉 {top_place['course']}")
    print("=====================================================================\n")

# 메인 실행 루프
while True:
    print("\n🌅 [2027 새해 해돋이 모임 관리 메뉴]")
    print("1. 후보지 및 등반 코스 보기")
    print("2. 참여자 등록 및 장소 투표하기")
    print("3. 참여 인원 명단 & 투표 결과 확인")
    print("4. 프로그램 종료")

    menu = input("원하는 메뉴 번호를 선택하세요 (1~4): ").strip()

    if menu == "1":
        show_places()
    elif menu == "2":
        vote_and_join()
    elif menu == "3":
        show_summary()
    elif menu == "4":
        print("🌅 2027년 새해 복 많이 받으세요! 프로그램을 종료합니다.")
        break
    else:
        print("⚠️ 올바른 번호(1~4)를 입력해 주세요.")
  

  
   
      

   
