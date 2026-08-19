student = {"python", "sql", "html", "java"}

required = {"python", "sql", "aws", "docker", "git"}

missing = required - student
matched = required & student

print("Matched Skills:")
for skill in matched:
    print("✅", skill)

print("\nSkills to Learn:")
for skill in missing:
    print("📚", skill)
