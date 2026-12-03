scores = list(map(int, input("Enter scores: ").split()))
p = int(input("Enter position: "))
new_score = int(input("Enter new_score: "))
scores[p] = new_score
print(f"Updated scores: {scores}")