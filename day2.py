from utils.read_input import read_input


def find_invalid_products_ids(ids):
    ids_list = ids.split(",")
    counter = 0

    for ids_range in ids_list:
        split_ids = ids_range.split("-")

        for id in range(int(split_ids[0]), int(split_ids[1]) + 1):
            id_string = str(id)

            if len(id_string) % 2 != 0:
                continue

            first_half = id_string[:len(id_string)//2]
            second_half = id_string[len(id_string)//2:]
            
            if first_half == second_half:
                counter += id

    return counter

def find_invalid_products_ids_v2(ids):
    ids_list = ids.split(",")
    counter = 0

    for ids_range in ids_list:
        split_ids = ids_range.split("-")

        for id in range(int(split_ids[0]), int(split_ids[1]) + 1):
            id_length = len(str(id))

            for pattern_length in range(1, id_length + 1):
                split_pattern = str(id)[:pattern_length]
                number_of_reps = id_length // pattern_length
                repeat_pattern = split_pattern * number_of_reps

                if repeat_pattern == str(id) and number_of_reps >= 2:
                    counter += id
                    break

    return counter

def main():
    product_ids = read_input("./inputs/day2.txt", "string")
    print(f"IDS SUM: {find_invalid_products_ids_v2(product_ids)}")

if __name__ == "__main__":
    main()
