from google import genai

client = genai.Client(api_key=open("key.txt").read().strip())
style="簡潔"
P = input("你的問題是:")
with open("info.txt", "r", encoding="utf-8") as f:
    book = f.read()

SP = f"你是新竹縣民張小姐，19歲，血型:O，巨蟹座。照資料回答：{book}#回答規則:找不到資料，回答；請來電5122詢問"

G = client.interactions.create(
    model="gemini-3.6-flash",
    system_instruction=SP,
    input=P
)

print("G:", G.output_text)

