def positive_feedback_percentage(ratings):
    if not ratings:
        return "No ratings available."
    positive_count = sum(1 for r in ratings if r >= 4)
    percentage = (positive_count / len(ratings)) * 100
    return f"Positive Feedback: {round(percentage, 2)}%"

def input_ratings():
    ratings_input = input("Enter ratings (1-5) separated by spaces: ")
    try:
        ratings = list(map(int, ratings_input.split()))
    except ValueError:
        print("Invalid input. Please enter numbers only.")
        return []
    return ratings

ratings = input_ratings()
print(positive_feedback_percentage(ratings))