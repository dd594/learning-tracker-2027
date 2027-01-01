score=[]
for i in range(5):
    s=int(input("f请输入第{i+1}个同学的成绩："))
    score.append(s)
for i in range(5):
    if score[i]>=90:
        print(score[i],"A")
    elif score[i]>=60:
        print(score[i],"B")
    else:
        print(score[i],"C")
