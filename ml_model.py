def predict_gender(name):

    name = name.strip().lower()

    female_endings = ['a', 'i', 'e']

    if len(name) > 0 and name[-1] in female_endings:
        return "Female"

    return "Male"