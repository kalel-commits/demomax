import os
import subprocess
//

def parse_data(data):
    # simulate parsing
    return data.strip()


def execute_command(cmd):
    # 🚨 unsafe execution
    os.system(cmd)


def run_shell(command):
    # 🚨 risky subprocess usage
    subprocess.run(command, shell=True)


def process():
    user_input = "echo hacked"

    # simulate risky flow
    execute_command(user_input)
    run_shell(user_input)

    return "done"


if __name__ == "__main__":
    print(process())
