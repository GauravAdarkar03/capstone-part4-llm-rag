from schema import ReviewSchema

def validate(data):

    try:
        review = ReviewSchema(**data)
        return review

    except Exception as e:
        print(e)