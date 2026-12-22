import argparse
from .config import load_config
from .experiment import ExperimentRunner


def main():
    parser = argparse.ArgumentParser(prog="eim-lab")
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run")
    run.add_argument("--config", required=True)
    args = parser.parse_args()
    if args.command == "run":
        result = ExperimentRunner(load_config(args.config)).run()
        print(f"Completed. Final knowledge: {result['world']['knowledge']}")


if __name__ == "__main__":
    main()
