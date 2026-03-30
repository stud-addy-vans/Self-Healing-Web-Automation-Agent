from parser.instruction_parser import InstructionParser


def test_parser():
    parser = InstructionParser()

    instructions = [
        "extract all prices",
        "get product titles",
        "extract ratings",
        "get all links"
    ]

    for instr in instructions:
        result = parser.parse(instr)
        print(f"\nInstruction: {instr}")
        print("Parsed:", result)


if __name__ == "__main__":
    test_parser()