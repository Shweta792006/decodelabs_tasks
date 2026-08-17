import gradio as gr
import ollama


def generate_copy(product, description, platform, tone, length, temperature, top_p):

    try:

        # Platform-specific prompt engineering
        if platform == "Instagram":

            platform_instruction = """
Create only one Instagram caption.

Rules:
- Start with an attractive hook.
- Use emojis.
- Keep it engaging and concise.
- Add 5-8 relevant hashtags.
- End with a call-to-action.
"""

        elif platform == "LinkedIn":

            platform_instruction = """
Create only one LinkedIn post.

Rules:
- Keep it professional.
- Highlight product value and benefits.
- Use business-oriented language.
- Keep it around 120-150 words.
- End with a professional call-to-action.
"""

        else:

            platform_instruction = """
Create only one marketing email.

Rules:
- Include Subject Line.
- Include Greeting.
- Write a convincing email body.
- End with a clear call-to-action.
"""


        prompt = f"""
Product Name:
{product}

Product Description:
{description}

Platform:
{platform}

Tone:
{tone}

Content Length:
{length}


{platform_instruction}


Important:
- Generate only the requested content.
- Do not create multiple options.
- Do not write for other platforms.
"""


        response = ollama.chat(

            model="gemma3:270m",

            messages=[

                {
                    "role": "system",
                    "content":
                    "You are an expert AI marketing copywriter who creates high converting marketing content."
                },

                {
                    "role": "user",
                    "content": prompt
                }

            ],

            options={

                "temperature": temperature,

                "top_p": top_p,

                "num_predict": 300

            }

        )


        return response["message"]["content"]


    except Exception as e:

        return f"Error occurred: {str(e)}"



demo = gr.Interface(

    fn=generate_copy,


    inputs=[


        gr.Textbox(
            label="Product Name",
            placeholder="Example: Premium Coffee"
        ),


        gr.Textbox(
            lines=5,
            label="Product Description",
            placeholder="Describe your product..."
        ),


        gr.Dropdown(

            choices=[
                "Instagram",
                "LinkedIn",
                "Email"
            ],

            value="Instagram",

            label="Platform"

        ),



        gr.Dropdown(

            choices=[

                "Professional",
                "Friendly",
                "Luxury",
                "Funny",
                "Exciting",
                "Minimal"

            ],

            value="Professional",

            label="Tone"

        ),



        gr.Dropdown(

            choices=[

                "Short",
                "Medium",
                "Long"

            ],

            value="Medium",

            label="Content Length"

        ),



        gr.Slider(

            minimum=0,

            maximum=1,

            value=0.7,

            step=0.1,

            label="Temperature"

        ),



        gr.Slider(

            minimum=0,

            maximum=1,

            value=0.9,

            step=0.1,

            label="Top-P"

        )

    ],



    outputs=gr.Textbox(

        lines=18,

        label="Generated Marketing Copy"

    ),



    title="🚀 Automated Copywriting & Tone Transformer",



    description="""

AI-powered marketing copy generator using Ollama + Gemma3:270m.

Generate platform-specific content with customizable tone and creativity.

"""

)



demo.launch()
