from app.services.openai_service import ask_llm
def create_social_posts(blog):
    prompt = f"""
    Convert this blog into:
    1. LinkedIn post
    2. Twitter/X thread
    3. Instagram caption
    Blog:
    {blog}
    """
    return ask_llm(prompt)
