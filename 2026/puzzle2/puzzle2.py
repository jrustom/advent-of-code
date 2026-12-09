from collections import defaultdict


program = """goovrrvvrorvyvyovoooyovgoyyovgrvgrgyorggogyyvyvroggrgygogrroyogoyvoyryrorgvogogvvoorgrogrrrggyvgrgovoovroygyrggrvrrrggyvvgyoyyvrrvryovyvrryrryoogrogovrrorrryyorroroovgorgvvgvrrrovgooryoyovgorvvogrvryyrrvgvgrrrygoyrryrrrvgvrvyyovrgvrorygrorgrrygrgoyoryyogrvvgrrygvoovvvyrrrgrrrvororrrorygrvvorrggrygyorovvrrrorvggrrgovgrorovogggooygrrgvvogvorgygorgrvogryrrrrrvvvyvvrgrgrorvoyogogooogrrgvvvvoyroorvvryggvorrryrorygvrryyvorgyorggovrrgororrvgvgoovooyvvvvyoyovogorrrrryovyrroggooorgvgroryrogggryygvygrrvygroyvrgogrvvogrvrgggggrgroogoryvgrvoororgogggvoyvoooyrvgyvgygovgvrygrvrvyryoyrygvgrvvvryvrggrvorvgyyryrroogovrvooryggvooyvrvrorvvgggyvogorgrrrroyovrrgrrooovovvrogrooyrgoovgvrrgorovgogvoggrorrorrovyggyorrrorrvrryrgorrroyorgrvryogovgvroovvrygvyvrrgrorroggvovooorrgyvgogyrooovyroyrrooyrgvgvoorogrvyvoyygorrrvorroroggrrovvrvrvrrgrorrrgyrygogvyrvrorovyvyrryrvryvrrrgggygrovvrroyvvyyoorvvvvogoyogvoogrrvggyrvgyrooorrrgovvgvyygorgrrvgrrryvrvroororyrorvyrvyvroorvgroor"""

distances = {
    'r': (0,6),
    'o': (1,5),
    'y': (2,4),
    'g': (3,3),
    'b': (4,2),
    'v': (5,1),
}

total_dist = 0

current_col = 'r'


def compute_distance(current_col, next_col) -> int:
    if next_col == current_col:
        return 6
    elif distances[current_col][0] < distances[next_col][0]:
        return (distances[next_col][0] - distances[current_col][0])
    else:
        return (distances[current_col][1] + distances[next_col][0])


for next_col in program:
    total_dist += compute_distance(current_col, next_col)
    current_col = next_col

print(total_dist)


# Part 2
program_colours = defaultdict(int)

for next_col in program:
    program_colours[next_col] += 1

total_dist = 0
current_col = 'r'

while True:
    # find next col with max distance, then exhaust that col
    max_dist = 0
    max_dist_col = "" 
    for next_col in filter(lambda col: program_colours[col] != 0, program_colours.keys()):
        curr_dist = compute_distance(current_col, next_col)
        if curr_dist > max_dist:
            max_dist = curr_dist
            max_dist_col = next_col

    if max_dist == 0:
        break

    # add first jump
    total_dist += max_dist
    program_colours[max_dist_col] -= 1

    # exhaust this colour
    total_dist += (6 * program_colours[max_dist_col])
    program_colours[max_dist_col] = 0

    current_col = max_dist_col


print(total_dist)
