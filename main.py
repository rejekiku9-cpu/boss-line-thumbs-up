import os

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out_file:
        out_file.write("You reacted 👍 to my raise request. Not a no, not a meeting - a thumbs-up, like I'd sent you a fun fact about otters. I think about that thumbs-up every day.\n")