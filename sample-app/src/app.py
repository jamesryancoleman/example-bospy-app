import bospy as bos

if __name__ == "__main__":
    print(f'== scanning the system model for all points ==')
    pts = bos.query_points() # an empty query returns all points
    names = {bos.get_name(p): p for p in pts}

    print(f'there are {len(names)} points in the system model. They are:')
    for n, p in names.items():
        print(f'{n} <{p}>')

    print(f'== finished scanning ==')