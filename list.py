#list = []
#리스트 패킹, 리스트 언패킹
'''
a=["기억?","나요?"]
input().split()
["기억?" , "나요?"]
print(a)
'''

로또 = [3,5,15,33,41,44]
print(로또[5:0:-1])
if 33 in 로또:
    print("33이 리스트에 있음")
else:
    print("33이 리스트에 없음")

로또2 = [2,12,15,24,33,39]
add_num = set(로또) | set(로또2)
print(f"로또 번호 합집합: {list(add_num)}")

print("-"*15)

new_list = list(range(2, 10, 2)) #짝수
second_list = [num*2 for num in new_list] #짝수의 2배

for i, num1 in enumerate(new_list):
    num2 = second_list[i]
    
    count = len(new_list)

    output_str = f"짝수: {num1}, 2배: {num2}, 개수: {len(new_list)}"
    
    if len(new_list) > 3:
            output_str += f", 리스트의 3번째 인덱스: {new_list[3]}"
        
    if new_list:
        output_str += f", 리스트의 마지막 인덱스: {new_list[-1]}"
         
        print(output_str)
        print("-"*15)


        # 새롭게 배운내용들 추가
        # 이차원 리스트 공부해보래요.. 또 밤샘공부하게 생김..