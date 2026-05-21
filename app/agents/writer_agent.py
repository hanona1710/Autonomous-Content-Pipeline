from app.services.openai_service import ask_llm
def write_blog(topic, audience, research):
    prompt = f"""
    Write a professional SEO-optimized blog post.
    Topic: {topic}
    Audience: {audience}
    Research:
    {research}
    """
    return ask_llm(prompt)
