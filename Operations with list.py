st = ["Apple" , "Guava" , "Mango" , "Banana" , "Kiwi"]

print("Length of list:", len(st))
print("First Element: ", st[0])
print("Last Element: ", st[-1])

st.append("Papaya")
print("Updated List :", st)

st.remove("Guava")
print("Updated list:", st)

st.sort()
print("Updated list:", st)

st.pop(1)
print("Updated list:", st)

st.reverse()
print("Updated list:", st)

print("Multiplication on list:", st*2)

st = st[:4]
print("Sliced list:", st)

st.clear()
print("Updated List:", st)
