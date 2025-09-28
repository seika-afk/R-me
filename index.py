####################### importsss

import sys
import pyfiglet
from InquirerPy import inquirer
from pathlib import Path
import google.generativeai as genai
from dotenv import  load_dotenv
import os
import warnings



########CONFIGS
warnings.filterwarnings("ignore")
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key,transport='rest')


################# TAKING IMPORTS from shell
files=sys.argv[1:]

if len(files)==0:
    print(":< No files specified.")
    sys.exit()
################# INTROUDCTION

f=pyfiglet.figlet_format("r-me",font="small")
print(f)


################# Choosing

# continue or refine

todo=inquirer.select(message="Alter :",
                     choices=["> continue","> alter"]
                     ).execute()

################## FN RELATED TO FILES


def get_location(file):
    for file in Path(".").rglob(file):
        return file
    raise FileNotFoundError(f"{file} not found in any subfolder")
    

def read_file(file):
    #read
    loc=get_location(file)
    with open(loc,"r") as f:
        text=f.read()
    return text


#####SAVING

def save(txt):
    with open("README.md","w") as f :
        f.write(txt)
    print(":> README.md Created !")



############# AI STUFF

def call_ai(txt):

    model=genai.GenerativeModel("gemini-2.5-flash")
    response=model.generate_content(txt)
    return response.text





######### MAIN PART
complete_text=""
    
for file in files:
     complete_text +=f"File name : {file} \n"
    
     complete_text+=read_file(file)
     complete_text+="----------------------------------------------------------\n"
     complete_text+="next file :\n"


prompt="""You are a Github README Generator. I will provide one or more files. 
Your task is to generate a professional, well-structured README in Markdown format. 
The README should include:
- Project title
- Description
- Features or functionalities
- Installation instructions
- Usage examples (based on the provided files)
- Any dependencies or requirements
- Optional: Notes, tips, or additional information you infer from the files
Ensure the README is clear, concise, and easy to read for developers.


Do not create a too long readme.
    """


readme_text=""
if todo =="> continue":

    final_prompt=prompt+"\n"+complete_text
    print("creating...")
    readme_text+=call_ai(final_prompt)
    save(readme_text)

else:
    complete_text+="----------------------------------------------------------\n" 
    complete_text +="\n ,Some things to focus : "
    print("Enter Your alteration : \n")
    inp=input("> ")
    print("creating...")
    final_prompt=prompt+"\n"+complete_text+"\n"+inp

    readme_text=call_ai(final_prompt)
    save(readme_text)
    
    
        

