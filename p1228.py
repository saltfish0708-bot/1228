print("+自由提問，打q，就離開        +")
print("+       健行資工張妍妤        +")
print("+---------------------------+")
while True:
    I = input("YY說: ")
    if I == 'q': break
    stream = client.models.generate_content_stream(
        model="gemini-3.5-flash",
        contents = I
    )

    for i in stream:
        print(i.text, end="", flush=True)
    print()

