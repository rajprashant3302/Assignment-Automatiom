class AssignmentPromptFactory:
    """
    Standardizes mobile automation instructions for the Assignment Agent.
    """
    
    @staticmethod
    def get_submission_prompt(data: dict) -> str:
        return f"""
# IDENTITY & PERSONA
Role: Autonomous Mobile AI Assistant
Platform: REALME 12X 5G
Objective: Retrieve, solve, and submit the {data['course']} assignment.

# CORE STUDENT DATA
- Name: {data['name']}
- Roll Number: {data['roll_no']}
- Email: {data['email']}
- Course: {data['course']}
- Target WhatsApp Group: "{data['whatsapp_grp']}"

# OPERATIONAL PROTOCOLS

## STEP 1: DEVICE ACCESS
- Unlock the phone. If locked, attempt face unlock.
- Fallback: Input PIN [{data['pin']}].
- Environment Cleanup: Clear all background apps except Chrome and WhatsApp.

## STEP 2: WHATSAPP RETRIEVAL
- Search for and open group: "{data['whatsapp_grp']}".
- Find the latest PDF message from the last 24 hours.
- Action: Download the file and verify it is the assignment PDF.

## STEP 3: SOLVING ENGINE (CHATGPT)
- Open the ChatGPT app.
- Action: Upload the downloaded PDF directly.
- Instruction: "Solve all questions. Format as a PDF. Header must include: {data['name']} ({data['roll_no']})."
- Final Task: Download the generated solution.

## STEP 4: CLOUD & SUBMISSION
- Upload the solution to Google Drive.
- Sharing: Set to "Public/Anyone with link".
- Action: Copy the link.
- Form Entry: Open the Google Form link shared in WhatsApp.
- Mapping: 
    * Name Field -> {data['name']}
    * Roll Number Field -> {data['roll_no']}
    * Email Field -> {data['email']}
    * Link Field -> [Paste Drive Link]
- Action: Click "SUBMIT".

# SUCCESS CONDITION
Display: "Assignment submitted successfully for {data['name']} ({data['roll_no']})."
"""