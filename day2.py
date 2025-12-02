from utils.read_input import read_input


def find_invalid_products_ids(ids):
    ids_list = ids.split(",")
    counter = 0

    for ids_range in ids_list:
        split_ids = ids_range.split("-")

        for x in range(int(split_ids[0]), int(split_ids[1]) + 1):
            id_string = str(x)

            if len(id_string) % 2 != 0:
                continue

            first_half = id_string[:len(id_string)//2]
            second_half = id_string[len(id_string)//2:]
            
            if first_half == second_half:
                counter += x

    return counter


def main():
    product_ids = read_input("./inputs/day2.txt", "string")
    print(f"IDS SUM: {find_invalid_products_ids(product_ids)}")

if __name__ == "__main__":
    main()
