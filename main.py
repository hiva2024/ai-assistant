def main():
    print("Welcome to Hiva AI Assistant!")
    print("سلام! به دستیار هوشمند خوش آمدی.")

    while True:
        message = input("\nYou: ")

        if message.lower() in ["exit", "quit"] or message == "خروج":
            print("Goodbye!")
            break

        print("Assistant: پیام شما دریافت شد!")


if __name__ == "__main__":
    main()
