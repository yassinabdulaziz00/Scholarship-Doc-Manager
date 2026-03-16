import os

def yassin_scholarship_manager():
    # File settings and Metadata
    filename = "scholarship_status.txt"
    owner_name = "Yassin Abdulaziz Ibrahim"
    
    # Core Document List (Requirements for Russia & Romania)
    documents = {
        "Valid International Passport": "❌ Pending",
        "High School Diploma / Transcript": "❌ Pending",
        "Certified Translation of Documents": "❌ Pending",
        "Statement of Purpose (Motivation Letter)": "❌ Pending",
        "Medical Examination Report": "❌ Pending",
        "Personal Curriculum Vitae (CV)": "❌ Pending"
    }

    # Load existing data if file exists
    if os.path.exists(filename):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                for line in file:
                    if " : " in line:
                        key, status = line.strip().split(" : ")
                        if key in documents:
                            documents[key] = status
        except:
            pass

    while True:
        # Professional CLI Interface
        print("\n" + "="*50)
        print(f"🚀 SCHOLARSHIP DOC MANAGER | Developed by:")
        print(f"👤 {owner_name}")
        print("="*50)
        
        # Displaying the documents
        docs_list = list(documents.keys())
        for i, doc in enumerate(docs_list, 1):
            print(f"{i:02d}. {doc:<40} [{documents[doc]}]")
        
        print("\n[ COMMANDS ]: (Type # to Update) | (Type 0 to Save & Exit)")
        
        choice = input("👉 Enter your selection: ").strip()

        if choice == "0":
            # Data Persistence (Writing to file)
            with open(filename, "w", encoding="utf-8") as file:
                for doc, status in documents.items():
                    file.write(f"{doc} : {status}\n")
            print(f"\n✅ Data saved successfully. Good luck, Yassin!")
            break
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(docs_list):
                target = docs_list[idx]
                # Toggle Logic (Pending vs. Ready)
                if "❌" in documents[target]:
                    documents[target] = "✅ READY"
                else:
                    documents[target] = "❌ Pending"
                print(f"🔄 Updated status for: {target}")
            else:
                print("⚠️ Error: Number not in list.")
        except ValueError:
            print("⚠️ Error: Please enter a valid number.")

# Entry Point
if __name__ == "__main__":
    yassin_scholarship_manager()
