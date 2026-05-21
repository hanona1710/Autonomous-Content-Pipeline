 app.agents.research_agent import research_topic
from app.agents.writer_agent import write_blog
from app.agents.social_agent import create_social_posts
from app.agents.reviewer_agent import review_content
def run_pipeline(topic, audience):
    research = research_topic(topic)
    blog = write_blog(topic, audience, research)
    social_posts = create_social_posts(blog)
    review = review_content(blog)
    return {
        "research": research,
        "blog": blog,
        "social_posts": social_posts,
        "review": review
    }
