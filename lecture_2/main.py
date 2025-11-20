def generate_profile(age: int) -> str:
    if age < 13:
        return "Child"
    elif age < 20:
        return "Teenager"
    else:
        return "Adult"


def generate_hobbies() -> list[str]:
    hobbies = []
    while True:
        hobby = input("Enter your favorite hobby or type 'stop' to finish: ")
        if hobby == "stop":
            break
        else:
            hobbies.append(hobby)
    return hobbies


def generate_hobbies_string(hobbies: list[str]) -> str:
    if not hobbies:
        return "You didn't mention any hobbies.\n"

    hobbies_str = ""
    for hobby in hobbies:
        hobbies_str += f"- {hobby}\n"
    return f"Favorite Hobbies ({len(hobbies)}):\n{hobbies_str}"


def main() -> None:
    full_name = input("Enter your full name: ")
    year = input("Enter your birth year: ")
    age = 2025 - int(year)
    life_stage = generate_profile(age)
    hobbies = generate_hobbies()

    profile = {
        "full_name": full_name,
        "year": year,
        "age": age,
        "life_stage": life_stage,
        "hobbies": hobbies,
    }

    print(
        "---\n"
        "Profile Summary:\n"
        f"Name: {profile['full_name']}\n"
        f"Age: {profile['age']}\n"
        f"Life Stage: {profile['life_stage']}\n"
        f"{generate_hobbies_string(profile['hobbies'])}"
        "---"
    )


if __name__ == "__main__":
    main()