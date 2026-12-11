"""Educational phishing classifier. All examples are fictional."""
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import re
PHISH = [
"Urgent verify your account or access will be suspended",
"Claim your prize now by submitting your bank details",
"Your mailbox is full confirm your password immediately",
"Security alert click the link to restore account access",
"Payment failed update your credit card details today",
"Congratulations you won a gift card claim your reward",
"Your account has been locked verify your identity",
"Unusual login detected follow this link to reset your password",
"Final notice pay the invoice using this unfamiliar link",
"Your package is held pay a release fee now",
"Act immediately to avoid account closure",
"Send your verification code to confirm your account",
"Refund available enter your banking information",
"Your subscription will expire confirm payment information",
"Confidential request purchase gift cards immediately",
"Confirm your credentials to avoid service interruption",
"Claim your lottery winnings by paying a processing fee",
"Verify your payroll account through this link"]
LEGIT = [
"Team meeting tomorrow at ten in conference room",
"Attached are the notes from our project discussion",
"Please review the draft report before Friday",
"Your library book is ready for pickup",
"Thanks for attending the training session",
"Here is the agenda for next week's meeting",
"Your appointment is scheduled for Monday afternoon",
"Please bring your laptop to the workshop",
"Monthly newsletter includes upcoming community events",
"Can we reschedule our lunch to Thursday",
"Your requested document is available in the shared folder",
"Reminder the office will be closed on Monday",
"Thank you for your feedback on the presentation",
"Please confirm attendance at the team picnic",
"Here are the updated project milestones",
"The quarterly budget discussion begins at noon",
"Your order was delivered to the reception desk",
"Please send the meeting minutes when you have time"]
TEST = [
("Urgent account suspension verify your password now",1),
("Claim your cash reward and submit bank details",1),
("Update credit card information to restore access",1),
("Please review the agenda for tomorrow's team meeting",0),
("Thanks for sharing the project report",0),
("Reminder your workshop begins Monday afternoon",0)]
def train():
    return make_pipeline(TfidfVectorizer(ngram_range=(1,2)), LogisticRegression(random_state=42)).fit(PHISH+LEGIT,[1]*len(PHISH)+[0]*len(LEGIT))
MODEL=train()
RULES={"Urgency":r"\burgent\b|immediately|final notice|act now","Credential request":r"password|credentials|verification code","Financial request":r"bank details|credit card|gift card|processing fee","Account pressure":r"suspend|locked|closure|restore access","Link present":r"https?://"}
def analyze(message):
    if not message.strip(): raise ValueError("Enter an email first.")
    score=float(MODEL.predict_proba([message])[0][1])
    return {"label":"Potential phishing" if score>=0.5 else "Likely legitimate","score":score,"flags":[k for k,v in RULES.items() if re.search(v,message,re.I)]}
if __name__=="__main__":
    for msg,y in TEST:
        print(y,analyze(msg))
    print("Correct:",sum(int(analyze(m)["score"]>=.5)==y for m,y in TEST),"/",len(TEST))
