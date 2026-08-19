##Set Functions/ frozenset

Skill = {"python", "AI","python"}
print(Skill)

required = {"python", "SQL"}

common = Skill & required
print(common)
common = Skill | required
print(common)
common = Skill - required
print(common)
common = Skill ^ required
print(common)
common = Skill.intersection(required)
print(common)
common = Skill.union(required)
print(common)
common = Skill.difference(required)
print(common)
common = Skill.symmetric_difference(required)
print(common)
common = Skill.issubset(required)
print(common)
common = Skill.issuperset(required)
print(common)
common = Skill.isdisjoint(required)
print(common)

frozen = frozenset(Skill)
print(frozen)

if "python" in frozen:
    print("Yes python is present in frozen set")


for item in frozen:
    print(item)

fs = frozenset({"Bangalore", "Chennai", "Delhi"})
for city in fs:
    if city == "Bangalore":
        print(city)

fs = frozenset({"life","death"})
fs.add("awake")
print(fs)