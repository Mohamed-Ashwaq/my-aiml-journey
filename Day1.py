name = "Mohamed Ashwaq"
domain = "Agriculture & Climate AI"
print("My name is:", name)
print("I am building a career in:",domain)
for day in range(1,8):
    print(f"Week goal - Day {day}: Learn, Build, Push to Github")
crops = ["Rice","Wheat", "Cotton", "Maize", "Sugarcane"]
print("\nCrops i will buold AI for:")
for crop in crops:
    print(" ->", crop)
    crop_water = {
        "Rice": 1200,
        "Wheat": 650,
        "Cotton": 800,
        "Maize": 900
    }
print("\n Water requirement analysis:")
for crop,Water in crop_water.items():
        if Water > 1000:
            print(f" {crop} needs High water: {Water}mm/year")
        elif Water >700:
            print(f" {crop} needs Medium water: {Water}mm/year")
        else:
            print(f" {crop} needs Low water: {Water}mm/year")