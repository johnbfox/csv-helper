import sys
import os
import subprocess
import openai
from openai import OpenAI

prompt = """
You are a helpful coding assistant. You will be given a description of how to clean a csv file.
You will need to generate the code to clean the csv file. The file will be read at 'input.csv' and
written to 'output.csv'. The code will not use any dependencies outside of the standard library.
The output will contain code only, no other text. The code generated should run as is. The output will
not contain any markdown annotations around the code"
"""

def generate_code(command):
    os.environ["OPENAI_API_KEY"] = API_KEY

    client = OpenAI()

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": prompt
            },
            {
                "role": "user",
                "content": command
            },
        ],
        temperature=0,
        max_tokens=2048,
    )
    generated_code = response.choices[0].message.content

    # Save the generated code to clean-generated.py
    with open("clean-generated.py", "w", encoding="utf-8") as f:
        f.write(generated_code)

if __name__ == '__main__':
    if len(sys.argv) < 4:
        print("Usage: python main.py <input_file> <output_file> <command>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]
    command = sys.argv[3]

    generate_code(command)

    subprocess.run([sys.executable, 'clean-generated.py', input_file, output_file, command])

    print("File successfully cleaned")