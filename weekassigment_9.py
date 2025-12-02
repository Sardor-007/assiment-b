def format_roster(names):
    final_list = []
    for name in names:
        name = name.strip().upper()
        if name:
            final_list.append(name)
    return final_list

student_list = ["  john doe ", "JANE SMITH", "   ", "alice wonderland", "bOb rOsS  "]
print(format_roster(student_list))