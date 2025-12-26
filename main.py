import colorama
from colorama import Fore , Style
from textblob import TextBlob

colorama.init()
print(f"{Fore.CYAN} 👋 Welcome to Sentiment Spy! 🕵️{Style.RESET_ALL}")
user_name=input(f"{Fore.MAGENTA}Please enter your name: {Style.RESET_ALL}").strip()
if not user_name:
    user_name=="Mystery Agent"

conversation_history=[]
print(f"\n{Fore.CYAN}Hello, Agent{user_name}")
print(f"Type {Fore.YELLOW} reset, {Fore.YELLOW} history, or {Fore.YELLOW} exit, to quit {Style.RESET_ALL}")

while True:
    user_input= input(f"{Fore.GREEN}>>{Style.RESET_ALL}").strip()

    if not user_input:
        print(f"{Fore.RED} INVALID INPUT! PLEASE ENTER CORRECT INPUT!{Style.RESET_ALL}")
        continue

    if user_input.lower() == "exit":
        print(f"{Fore.BLUE} Exiting Sentiment Spy! Farewell Agent{user_name}!{Style.RESET_ALL}")
        break
    elif user_input.lower() == "reset":
        conversation_history.clear()
        print(f"{Fore.CYAN} Exiting Sentiment Spy! Farewell Agent{user_name}! ALL HISTORY HAS BEEN DELETED{Style.RESET_ALL}")
        continue
    elif user_input.lower() == "history":
        if not conversation_history:
            print(f"{Fore.YELLOW} THERE IS NOTHING IN THE HISTORY!{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW} THERE IS NO CONVERSATION HISTORY!{Style.RESET_ALL}")

            for idx,(text,polarity,sentimenttype) in enumerate(conversation_history, start=1):
                if sentimenttype == "positive":
                    color=Fore.GREEN
                    emoji = "😊"
                elif sentimenttype == "negative":
                    color=Fore.RED
                    emoji = "😒"
                else: 
                    color=Fore.YELLOW
                    emoji = "🕵️"
                
                print(f"{idx}, {color}, {emoji}, {text}"f"(Polarity:{polarity:.2f}, {sentimenttype}){Style.RESET_ALL}")
        continue
    polarity=TextBlob(user_input.sentiment.polarity)
    if polarity>0.25:
        sentimenttype == "positive"
        color=Fore.GREEN
        emoji = "😊"
    elif polarity<-0.25:
        sentimenttype == "negative"
        color=Fore.RED
        emoji = "😒"
    else: 
        sentimenttype == "neutral"
        color=Fore.YELLOW
        emoji = "🕵️"
    conversation_history.append(user_input,polarity,sentimenttype)
    print(f"{color}, {emoji}, {sentimenttype}, sentiment detected."f"(Polarity: {polarity: 0.2f}){Style.RESET_ALL}")