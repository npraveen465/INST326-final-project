import sys
from Mystery_Game import parse_args, story_info

scene = parse_args(sys.argv[1:])
choice = int(input(f"Pick a branch (1-{len(scene)}): "))
story_info(choice, scene)