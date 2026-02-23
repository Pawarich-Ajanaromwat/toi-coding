score_base = int(input())
score_bonus = int(input())
play_count = int(input())

multi = 1
if play_count > 3:
    multi = 1.5
total_score = (score_base + score_bonus) * multi

print(int(total_score))

score_code = ""
if total_score >= 1500:
    score_code = "5"
elif total_score >= 1000:
    score_code = "4"
elif total_score >= 500:
    score_code = "3"
elif total_score >= 200:
    score_code = "2"
else:
    score_code = "1"
    
print(score_code)

special_code = "0"
if score_code == "5" and play_count >= 7:
    special_code = "99"
elif score_code == "4" and score_base > 300:
    special_code = "88"
else:
    special_code = "0"
print(special_code)