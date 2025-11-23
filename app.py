from agent import user_request_agent, source_manager_agent, question_designer_agent, markdown_formatting_agent
import gradio as gr
from  utils.documents import Documents

from utils.source import Source
source_manager = Source()
source_manager.load()

async def run_agents(query:str):
    yield "Analyzing request..."
    request_of_user = await user_request_agent.agent.run(query)
    if request_of_user.number_of_questions > 0 and request_of_user.source != "":
        yield f"I got it; i'll design {request_of_user.number_of_questions} questions from {request_of_user.source} \n Finding source..."
        sources_of_questions = await source_manager_agent.agent.run(request_of_user.source)
        if len(sources_of_questions) > 0:
            for source_of_question in sources_of_questions:
                yield f"I find {source_of_question.name}\n Uploading the source..."
                source_manager.upload(source_of_question.path)
            yield f"I'll design {request_of_user.number_of_questions} questions; please wait"
            questions = await question_designer_agent.agent.run(str(request_of_user))
            if len(questions) > 0:
                output_name = Documents._create_name("qestions")
                word_output_path = Documents._create_path("docx", output_name)
                Documents.write_to_word(questions=questions, output=word_output_path)
                Documents.convert_docx_to_pdf(word_output_path)
                yield f"Your questions saved in the {str(word_output_path).replace('.docx', '.pdf')} \n I'll write those here: "
                markdown = await markdown_formatting_agent.agent.run(str(questions) +str({'pdf_path': str(word_output_path).replace("docx", "pdf")}))
                yield markdown
            else:
                yield "Sorry, I couldn't design questions. Please try again."
        else:
            yield "Sorry, I couldn't find any source match with your query."
    else:
        yield "Sorry, I don't understand your query. i need to know number of questions and source"

async def run(query:str):
    try:
        async for chunk in run_agents(query):
            yield chunk
    except Exception as error:
        yield f"Something went wrong :{error}\n Try again later"

with gr.Blocks(theme=gr.themes.Default(primary_hue="sky")) as ui:
    gr.Markdown("Question Designer Agent")
    query_textbox = gr.Textbox(label="Say how many questions you need? \n I'll design those for you")
    run_button = gr.Button("Generate", variant="primary")
    report = gr.Markdown(label="Report:")
    run_button.click(fn=run, inputs=query_textbox, outputs=report)
    query_textbox.submit(fn=run, inputs=query_textbox, outputs=report)

ui.launch(inbrowser=True)
