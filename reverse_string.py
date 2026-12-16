def reverse_string(str):
    result=""
    for i in str:
        result=i+result
    print("The final string is "+result)

def reverse_string_slicing(str):
    result=str[::-1]
    print("The final string is "+result)
reverse_string('world')
reverse_string_slicing('california')