#!/usr/bin/env -S uv run --script

from utils import read_input_lines


def disk_str(disk: dict):
    max_pos = max(disk.keys()) + 1

    vals = [str(disk.get(pos, ".")) for pos in range(0, max_pos)]

    return "".join(vals)


def checksum(disk: dict) -> int:
    return sum([pos * file_id for pos, file_id in disk.items()])


if __name__ == "__main__":
    lines = read_input_lines()

    line = lines[0]

    disk = dict()
    free = []
    free_chunks = {}
    file_chunks = {}

    disk_index = 0
    for pos, ch in enumerate(line):
        length = int(ch)
        if pos % 2 == 0:
            file_chunks[pos // 2] = (pos, length)
            for _ in range(0, length):
                disk[disk_index] = pos // 2
                disk_index += 1
        else:
            # these are free spots
            free_chunks[disk_index] = length
            for _ in range(length):
                free.append(disk_index)
                disk_index += 1

    print(f"created disk:   {disk_str(disk)}")
    defagged_disk = disk.copy()

    while len(free) > 0 and min(free) < max(disk.keys()):
        free_loc = min(free)
        block_loc = max(defagged_disk.keys())
        defagged_disk[free_loc] = defagged_disk[block_loc]
        free.remove(free_loc)
        del defagged_disk[block_loc]

    print(f"defragged disk: {disk_str(defagged_disk)}")
    print(f"disk checksum {checksum(defagged_disk)}")

    # part 2
    second_disk = disk.copy()
    max_file_id = max(disk.values())

    for file_id in range(max_file_id, 0, -1):
        # Get the chunks we can use ordered by position
        chunks_to_use = [(position, size) for position, size in free_chunks.items()]
        chunks_to_use.sort(key=lambda c: c[0])

        pos, length = file_chunks[file_id]
        for chnk_pos, chnk_size in chunks_to_use:
            if chnk_size >= length and chnk_pos < pos:
                # we can move the file
                for i in range(length):
                    second_disk[chnk_size + i] = file_id
                    del second_disk[pos + i]
                remainder = chnk_size - length
                del chunks_to_use[chnk_pos]
                if remainder > 0:
                    # add in a chunk
                    chunks_to_use[chnk_pos + length] = remainder
                break

        pass

    ######

    D = line

    disk = dict()
    free = set()
    chunks = {}
    fmap = {}

    p = 0
    for i, ch in enumerate(D):
        if i % 2 == 0:
            fmap[i // 2] = (p, int(ch))
            for _ in range(int(ch)):
                disk[p] = i // 2
                p += 1
        else:
            chunks[p] = int(ch)
            for _ in range(int(ch)):
                free.add(p)
                p += 1

    mf = max(disk.values())
    for fn in range(mf, 0, -1):
        cm = [(p, s) for p, s in chunks.items()]
        cm.sort(key=lambda x: x[0])

        start, size = fmap[fn]
        for cs, cz in cm:
            if cz >= size and cs < start:
                # the file moves
                for i in range(size):
                    disk[cs + i] = fn
                    del disk[start + i]
                rem = cz - size
                del chunks[cs]
                if rem > 0:
                    chunks[cs + size] = rem
                break

    import pdb

    pdb.set_trace()
