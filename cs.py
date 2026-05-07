with open("practice.text","r")as f:
    data = f.read()
new_data =data.replace("jamil","talha")
print(new_data)
with open("practice.text","w")as f:
        f.write(new_data)
