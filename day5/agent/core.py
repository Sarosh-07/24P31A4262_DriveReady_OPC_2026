from datetime import date
import os

def priority_score(task):
    # Deadline proximity + importance + modest urgency bonus
    try: days=(date.fromisoformat(task['due_date'])-date.today()).days
    except Exception: days=7
    urgency= 10 if days<0 else 8 if days==0 else 5 if days<=2 else 2 if days<=7 else 0
    importance={'Low':1,'Medium':3,'High':5}.get(task.get('importance'),3)
    return urgency+importance+(1/max(float(task.get('hours',1)),0.25))

def agent_response(tasks):
    top=tasks[:3]
    lines=['Here is a suggested focus plan based on your deadlines and importance:']
    for i,t in enumerate(top,1):
        lines.append(f"{i}. {t['title']} — due {t['due_date']} ({t['importance']} priority, about {t['hours']}h)")
    total=sum(float(t.get('hours',0)) for t in top)
    lines.append(f"Estimated time for these top tasks: {total:.1f} hours. Adjust this plan to your available time.")
    return '\n'.join(lines)

def break_task(title,details=''):
    # Lightweight local tool fallback; optionally ask Gemini when configured.
    api_key=os.getenv('GEMINI_API_KEY')
    if api_key:
        try:
            from google import genai
            client=genai.Client(api_key=api_key)
            prompt=f"Break this task into 4-6 clear actionable steps. Keep concise. Task: {title}. Details: {details}"
            result=client.models.generate_content(model=os.getenv('GEMINI_MODEL','gemini-2.5-flash'),contents=prompt)
            if result.text: return result.text
        except Exception:
            pass
    return f"Suggested steps for **{title}**:\n1. Clarify the goal and requirements.\n2. Gather the materials or information needed.\n3. Complete the first small part.\n4. Finish the remaining work.\n5. Review and check your result.\n6. Mark the task complete. (Add GEMINI_API_KEY to enable AI-generated steps.)"
