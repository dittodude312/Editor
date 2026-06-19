from os import listdir

def run_code(code_string):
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
    return None


def write_code():
    line_num = 1
    line_list = []
    code_string = ""

    while True:
        current_line = input(f"{line_num:2>} | ")
        line_num += 1

        if current_line == "~run":
            break

        line_list.append(current_line)

    for line in line_list:
        code_string += (line + "\n")

    return line_list, code_string


def save_code(lines, project_name, file_name):
    lines = [x + "\n" for x in lines]
    files = listdir(f"projects/{project_name}")

    with open(f"projects/{project_name}/{file_name}", "w") as file:
        file.writelines(lines)
    

def open_file():
    project_list = listdir("projects")
    for proj in project_list: print(proj)

    while True:
        cw_project = input("Enter the project to work in: ")

        if cw_project not in project_list:
            print("Project does not exist.")
            continue

        break

    file_list = listdir(f"projects/{cw_project}")
    for file in file_list: print(file)

    #print("1 - Open file\n" \
    #      "2 - Create new file")
    #selection = input("Enter your selection: ")


    while True:
        cw_file = input("Enter the file to work in: ")
        
        if cw_file not in file_list:
            print("File does not exist.")
            continue
        break

    return cw_project, cw_file


def main():
    cw_project, cw_file = open_file()

    line_list, code_string = write_code()

    run_code(code_string)
    save_code(line_list, cw_project, cw_file)


if __name__ == "__main__":
    main()