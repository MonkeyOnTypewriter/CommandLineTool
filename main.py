class InvalidInputException(Exception):
    pass

class Prompt:
    def __init__(self, name, prompt_text, input_options):

    #input_options is a dict where each key is an input option and each value is a prompt object.
        self.name=name
        self.prompt_text=prompt_text
        self.input_options=input_options

    def print_options(self):
        for option in self.input_options.keys():
            print(f'enter {option} to {self.input_options[option].name}')

    def print_prompt(self):
        print(self.prompt_text)

    def process_input(self,user_input):
        if user_input in self.input_options.keys():
            return self.input_options[user_input]
        raise InvalidInputException("invalid input")


def cli_loop(prompt_object):
    try:
        prompt_object.print_prompt()
        prompt_object.print_options()
        user_input = input()
        next_prompt_object = prompt_object.process_input(user_input)
        cli_loop(next_prompt_object)
    except KeyboardInterrupt:
        print('goodbye.')
        return
    except Exception as e:
        print(f"error: {e}.")
        print("returning to previous state...")
        cli_loop(prompt_object)


if __name__ == "__main__":
    option_a_prompt = Prompt(name="do option a", prompt_text="You choose option a!", input_options={})
    initial_prompt= Prompt(name="start", prompt_text="Welcome!", input_options={'a':option_a_prompt})
    cli_loop(initial_prompt)
