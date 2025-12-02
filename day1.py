from utils.read_input import read_input

CEILING = 100
INITIAL_DIAL = 50

def calculate_rotation(direction, dial, steps):
    if direction == 'R':
        new_dial = (dial + steps) % CEILING
        clicks = (dial + steps) // CEILING - dial // CEILING
    elif direction == 'L':
        new_dial = (dial - steps) % CEILING
        if dial == 0:
            clicks = steps // 100
        else:
            clicks = (steps + (CEILING - dial)) // CEILING

    return { "new_dial": new_dial, "clicks": clicks }

def get_password(rotations: list):
    dial = INITIAL_DIAL
    steps = []
    counter = 0

    for rotation in rotations:
        direction = rotation[0]
        steps = rotation[1:]

        current_rotation = calculate_rotation(direction, dial, int(steps))

        dial = current_rotation['new_dial']
        counter += current_rotation['clicks']

    return counter

def main():
    rotations = read_input('./inputs/day1.txt')
    password = get_password(rotations)

    print("PASSWORD: ", password)

if __name__ == "__main__":
    main()