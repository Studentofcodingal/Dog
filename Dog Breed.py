class dog:
    def __init__(self, dog_color, dog_breed):
        self.dog_color = dog_color
        self.dog_breed = dog_breed

breed1 = "Golden Retriever"
color1 = "Golden"

dog1 = dog(color1, breed1)

print(f"Dog color : - {dog1.dog_color}, Dog breed : - {dog1.dog_breed}")

breed2 = "German Shepard"
color2 = "Brown"

dog2 = dog(color2, breed2)

print(f"Dog color : - {dog2.dog_color}, Dog breed : - {dog2.dog_breed}")