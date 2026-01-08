"""
Stlish Bio generator for insta or twitter

Create a python utility that ask the user for few key details and generate a short, stylish bio that could be use for social media profiles like instagram or twitter.

Your program should :

1 - Prompt the user to enter their name
- Name
- Profession
- One liner passion or goal
- Fevorite emoji (Optional)
- Website's handler 

2 - Generate the 2 3 lines bio using the inputs. It should feel like, modern , concise and cachy
Add optional hashtags or emoji for flair. 

"""
import textwrap
from typing import Optional # Use Optional when a value can legitimately be missing/absent.

# def validation(user_input:str) -> bool:

#   if all(char.isalpha() or char in '-' or char in '/' or char in ' ' or char in '.' or char in ':'  for char in user_input):
#     return True 
#   else:
#     return False
  
def get_user_input(user_prompt:str,is_required:bool=True) -> Optional[str]:

  while True:
    user_input = input(user_prompt).strip()

    if not user_input and is_required:
       print("This field is required. Please fill this field .")
       continue
    
    if not user_input and not is_required:
      return None
    
    if user_input and is_required:
    #   is_valid = validation(user_input)
    #   if is_valid:
        return user_input.strip().title()
    #   else:
    #      print("Please valid user data!")

# Bio formatter
def bio_formatter(name:str , profession:str,one_liner:str,fev_emoji:str,web_handler:str) -> str:
  
   return ( 
  f'Name : {name}\n'
  f'Profession : {profession}\n'
  f'{one_liner} {fev_emoji}\n'
  f'handler : {web_handler}\n' )

def main() -> None:

  print("Welcome to Instagram or Twitter bio generator!")
  
  name = get_user_input("Enter your name :")
  profession = get_user_input("Enter your profession :")
  one_liner = get_user_input("Enter one liner for insta or twitter :")
  fev_emoji = get_user_input("Enter fevorite emoji :")
  web_handler = get_user_input("Enter your website handler :")

  bio_info = bio_formatter(
    name=name,
    profession=profession,
    one_liner=one_liner,
    fev_emoji=fev_emoji,
    web_handler=web_handler      
    )          
  print("*"*50)
  print(textwrap.dedent(bio_info)) # textwrap.dedent() : It use to remove extra white spaces.
  print("*"*50)

  save = input("Do you want to save this bio into a text file? (y / n)").lower()

  if save == 'y':
    file_name = f"{name.lower().replace(" ", '_')}_bio.text"
    with open(file_name, 'w', encoding="utf-8") as f:
       f.write(bio_info)
    print("File save successfuly!")   

if __name__== "__main__":
    try:
      main()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        print("Please try running the program again.")  