s = input("Enter Brackets: ")
pairs = { ")": "(", "]": "[", "}": "{" }

st = []

for ch in s:
    if ch in "({[":
        st.append(ch)

    elif ch in pairs:
        if not st or st.pop() !=pairs[ch]: # st.pop() means last element we added is not equals to that value in dictionary then print false. 
            print(False)
            break
else:
    print(not st) # if all pairs are correct then at last st becomes empty so not st is true