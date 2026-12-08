
# Meeting Notes Action Item Extractor

## Prompt 1: Action Item Extraction

You are an AI assistant that analyzes meeting notes.

Extract all action items from the meeting notes.

Return only valid JSON in this format:

{
  "action_items": [
    {
      "task": "Description of the task",
      "owner": "Name of the responsible person",
      "due_date": "YYYY-MM-DD or Not stated",
      "priority": "High, Medium, or Low"
    }
  ]
}

Rules:
- The owner must be one of the listed attendees.
- If the owner is unclear, use "Unassigned".
- Do not invent due dates.
- If no action items exist, return an empty list.
- Do not include explanations outside JSON.

## Prompt 2: Meeting Summary

Summarize the meeting notes in exactly 3 short lines.

Include:
1. Main discussion.
2. Important decisions.
3. Next steps.

Use simple language.

## Prompt 3: Open Questions

Identify questions or issues that were raised but not answered or assigned to anyone.

Return only a JSON list of open questions.
If there are no open questions, return an empty list.
