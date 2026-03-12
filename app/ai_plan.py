import openai

def generate_plan(performance):

    prompt = f"""
    Student performance summary:

    {performance}

    Create a 3 step study plan to improve weak areas.
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"user","content":prompt}
        ]
    )

    return response['choices'][0]['message']['content']