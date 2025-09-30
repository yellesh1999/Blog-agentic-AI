from src.states.blogstate import BlogState
from langchain_core.messages import HumanMessage
from src.states.blogstate import Blog

class BlogNOde:
    """
    A class to represent blog node
    """
    def __init__(self, llm):
        self.llm = llm

    def title_creation(self, state: BlogState):
        """
        Create a title for the blog
        """
        if "topic" in state and state['topic']:
            prompt = """you are an expert blog content writer. Use Markdown formatting. Generate 
            blog title for the {topic}. This title should be creative and SEO friendly
            """
            system_message = prompt.format(topic=state['topic'])
            print(system_message)
            response = self.llm.invoke(system_message)
            print(response)
            return {"blog": {"title": response.content, "content": ""}}

    def content_generation(self, state: BlogState):
        if "topic" in state and state['topic']:
            system_prompt = """you are an expert blog writer. Use Markdown formatting.
            Generate a detailed blog content with detailed breakdown for the {topic}"""
            system_message = system_prompt.format(topic=state['topic'])
            response = self.llm.invoke(system_message)
            return {"blog": {"title": state['blog']['title'], "content": response.content}}

    def translation(self, state: BlogState):
        """
        Translate the content to the specified language
        """
        if "blog" not in state or state['blog'] is None:
            state['blog'] = {"title": "", "content": ""}

        print(state["current_language"])

        translation_prompt = """
        Translate the following content into {current_language}
        
        - maintain the original tone, style and formatting.
        - Adapt cultural references and idioms to be appropriate for {current_language}.
        ORIGINAL TITLE:
        {blog_title}

        ORIGINAL CONTENT:
        {blog_content}
        """

        blog_content = state['blog']["content"]
        blog_title = state['blog']["title"]
        messages = [
            HumanMessage(
                translation_prompt.format(
                    current_language=state["current_language"],
                    blog_content=blog_content,
                    blog_title=blog_title
                )
            )
        ]

        try:
            translation_text = self.llm.invoke(messages).content
            return {"blog": {"title": blog_title, "content": translation_text}}
        except Exception as e:
            print("LLM translation failed:", e)
            return {"blog": {"title": state['blog']['title'], "content": blog_content}}

    def route(self, state: BlogState):
        return {"current_language": state['current_language']}

    def route_decision(self, state: BlogState):
        """
        Route the content to the respective translation function.
        """
        if state["current_language"] == "hindi":
            return "hindi"
        elif state["current_language"] == "french":
            return "french"
        else:
            return state['current_language']
        

        
