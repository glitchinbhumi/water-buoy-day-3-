# 5 yaha pe as a attribute liya hai for the atmost level of rainfall and water level for cloud seeding
def cloud_seeding_decision(rainfall, water_level):
    if rainfall < 5 and water_level < 1.5:
        return "☁️ CLOUD SEEDING RECOMMENDED"
    else:
        return "☁️ CLOUD SEEDING NOT REQUIRED"
