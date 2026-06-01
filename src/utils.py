
#CLEAN FUNCTION
def cleanName(name):
    return name.strip().title()


#ENGINEERING FUNCTION
def gasLevel_category(tank_percentage):
    if tank_percentage > 50:
        return "High"
    elif tank_percentage >= 20:
        return "Medium"
    else:
        return "Low"




