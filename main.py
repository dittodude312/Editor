from os import listdir

def run_code(line_list):
    code_string = ""
    for line in line_list:
        code_string += (line + "\n")
    try:
        execute = compile(code_string, "", "exec")
    except Exception:
        print("An error occured while compiling program")
        return None

    print()
    print("TERMINAL OUTPUT -")
    print("_"*30)
    print()
    
    try:
        exec(execute)
    except NameError:
        print("Code encountered NameError exception during execution")
    except ValueError:
        print("Code encountered ValueError exception during execution")
    except SyntaxError:
        print("Code encountered SyntaxError exception during execution")
    except Exception:
        print("Code encountered Exception during execution")

    print("_"*30)
    input("PRESS ENTER TO CONTINUE ")
    print()
    return None


def write_code(existing_lines = []):
    line_num = 1
    line_list = existing_lines

    for line in line_list:
        print(f"{line_num:2>} | {line}")
        line_num += 1
    
    while True:
        current_line = input(f"{line_num:2>} | ")

        if current_line == "~save":
            break
        elif current_line == "~run":
            run_code(line_list)
            reprint(line_list)
        elif current_line == "~edit":
            line_list = edit_line(line_list)
        elif current_line == "~reprint":
            print()
            reprint(line_list)
        elif current_line == "~help":
            print("~save\n" \
                  "\tClose file and save changes\n" \
                  "~run\n" \
                  "\tRun code as is\n" \
                  "~edit\n" \
                  "\tChange as single line of code\n" \
                  "~reprint\n" \
                  "\tRedisplay all lines of code")
        else:
            line_list.append(current_line)
            line_num += 1

    return line_list


def edit_line(line_list):
    while True:
        try:
            edit_number = int(input("X | Enter line # to edit: "))
            if edit_number > len(line_list) or edit_number < 0:
                print("! | Line number out of range.")
                continue
        except ValueError:
            print("! | Invalid input.")
            continue
        else: break
        
    new_line = input(f"{edit_number} | ")
    line_list[edit_number - 1] = new_line
    return line_list


def reprint(line_list):
    for index, line in enumerate(line_list):
        print(f"{index + 1} | {line}")
    
    return None


def save_code(lines, project_name, file_name):
    lines = [x + "\n" for x in lines]

    with open(f"projects/{project_name}/{file_name}", "w") as file:
        file.writelines(lines)
    

def open_file(project):
    file_list = listdir(f"projects/{project}")

    for file in file_list:
        print(f"- {file}")
    
    while True:
        cw_file = input("Enter file to edit: ")

        if cw_file not in file_list:
            print("File does not exist.")
            continue

        return cw_file


def open_project():
    project_list = listdir("projects")

    for project in project_list:
        print(f"- {project}")
    while True:
        cw_project = input("Enter project to work in: ")

        if cw_project not in project_list:
            print("Project doesn't exist.")
            continue

        return cw_project


def load_code(cw_project, cw_file):
    with open(f"projects/{cw_project}/{cw_file}", "r") as file:
        return [x[:-1] for x in file.readlines()]


def main():
    cw_project = open_project()
    print()
    cw_file = open_file(cw_project)


    line_list= write_code(load_code(cw_project, cw_file))

    save_code(line_list, cw_project, cw_file)


if __name__ == "__main__":
    main()