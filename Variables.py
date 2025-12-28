main_name = "Bernard"
main_surname = "Claude"
age = 27
location = "Brussels"

print(f"Hy my name is {main_name} {main_surname}. I was born in {location} and i'm {age} years old")

#array in Python
social_medias = ["Facebook","Instagram","Linkedin"]
print(social_medias[1])

#Index of string
language = "Javascript"
print(language[7])

#Modified value in array
social_medias[1] ="Pinterest"
print(social_medias)

#add a social media in the array : append method
social_medias.append("X")
print(social_medias)

#delete a element from array : remove method
social_medias.remove("X")
print(social_medias)

#Put the element in order : sort method
social_medias.sort()
print(social_medias)



#Tuple ( can't be modify )
list_of_numbers =(0,1,2,3)
print(list_of_numbers)

new_list_of_numbers =("Four","Five","Six")

final_result = list_of_numbers + new_list_of_numbers
print(final_result)


#doing a error
#print(social_medias[4])