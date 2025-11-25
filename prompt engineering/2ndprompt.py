def create_prompt():
    topic = input("enter the topic for the story")
    tone = input("enter the tone (e.g:serious, friendly, adenturous, humorous)")

    prompt = f"write a {tone} story about {topic}"
    return prompt

user_prompt = create_prompt()
print("generated prompt", user_prompt)