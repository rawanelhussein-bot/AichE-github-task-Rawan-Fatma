def introduce_member():
    members = [
        {
            "name": "Rawan Elhussein",
            "department": "Chemical Engineering Department",
            "university": "Cairo University",
            "interest": "Artificial Intelligence",
        },
        {
            "name": "Fatma Abdelraouf",
            "department": "Computer Science",
            "university": "Cairo University",
            "interest": "Full Stack Development",
        },
    ]

    print("=== AIChE Cairo University Chapter ===")
    for m in members:
        print(f"Name: {m['name']}")
        print(f"Department: {m['department']}")
        print(f"University: {m['university']}")
        print(f"Technical Interest: {m['interest']}")
        print("---")

introduce_member()