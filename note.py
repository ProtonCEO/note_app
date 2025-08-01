import os
from datetime import datetime

NOTES_FILE = "notes.txt"

def load_notes():
    if not os.path.exists(NOTES_FILE):
        return []
    with open(NOTES_FILE, "r") as f:
        return [line.strip() for line in f.readlines()]

def save_note(content):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(NOTES_FILE, "a") as f:
        f.write(f"[{timestamp}] {content}\n")

def view_notes():
    notes = load_notes()
    if not notes:
        print("📝 No notes yet.")
    else:
        print("\n📝 Your Notes:")
        for idx, note in enumerate(notes, 1):
            print(f"{idx}. {note}")
    print()

def search_notes():
    keyword = input("Enter keyword to search: ").strip().lower()
    found = False
    for note in load_notes():
        if keyword in note.lower():
            print(f"🔍 Found: {note}")
            found = True
    if not found:
        print("❌ No match found.")
    print()

while True:
    print("📝 Note-Taking App")
    print("[1] Add new note")
    print("[2] View all notes")
    print("[3] Search notes")
    print("[4] Quit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        content = input("Enter your note: ").strip()
        if content:
            save_note(content)
            print("✅ Note saved.\n")
    elif choice == "2":
        view_notes()
    elif choice == "3":
        search_notes()
    elif choice == "4":
        print("👋 Goodbye!")
        break
    else:
        print("❌ Invalid choice. Pick 1–4.\n")

