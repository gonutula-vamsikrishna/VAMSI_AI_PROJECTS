def recommend(interest, level, likes_math):
    rules = {
        ("coding","beginner","yes"): "Python fundamentals and problem solving",
        ("coding","beginner","no"): "Block-based programming, then Python",
        ("data","beginner","yes"): "Python, statistics, and data analysis",
        ("data","beginner","no"): "Spreadsheets and visual data exploration",
        ("ai","beginner","yes"): "Python, algebra basics, and introductory machine learning",
        ("ai","beginner","no"): "AI concepts, visual tools, and simple Python",
    }
    return rules.get((interest, level, likes_math), "Start with basic computer science and explore your interests.")

if __name__ == "__main__":
    interest = input("Interest (coding/data/ai): ").lower().strip()
    level = input("Level (beginner): ").lower().strip()
    math = input("Do you enjoy maths? (yes/no): ").lower().strip()
    print("Expert system recommendation:", recommend(interest, level, math))
