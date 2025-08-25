#list = []
#리스트 패킹, 리스트 언패킹
a=["기억?","나요?"]
input().split()
["기억?" , "나요?"]
print(a)

로또 = [3,5,15,33,41,44]
print(1,2)
print(-1)
print(로또[5:0:-1])
if 33 in 로또:
    print("33이 리스트에 있음")
else:
    print("33이 리스트에 없음")

로또2 = [2,12,15,24,33,39]
a=set(로또+로또2)
print(list(a))

new_list=[]
second_list=[]
for i in range(1,10):
    if (i)%2==0:
        new_list.append(i)

        i2 = i*2
        second_list.append(i2)

        print([f"짝수 :{i}, 2배로 만든 값: {i2}"])
        count=len(new_list)
        print(f"리스트의 요소개수:{count}")

        if len(new_list) > 3:
            print(f"리스트의 3번째 인덱스:{new_list[3]}")
        
        #len()함수를 이용해 인덱스 마지막 값을 출력
        if new_list:
            last_index = len(new_list) -1
            print(f"리스트의 마지막 인덱스값:{new_list[last_index]}")
        