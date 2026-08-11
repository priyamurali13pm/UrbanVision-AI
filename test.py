print("START")

from services.complaint_service import analyze_complaint

print("IMPORT SUCCESS")

result = analyze_complaint("Huge potholes on the road.")

print("RESULT:", result)

print("END")