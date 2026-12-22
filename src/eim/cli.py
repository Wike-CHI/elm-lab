import argparse

from .config import load_config
from .experiment import ExperimentRunner
from .replay import verify_run


def main():
    parser = argparse.ArgumentParser(prog="eim-lab")
    sub = parser.add_subparsers(dest="command", required=True)

    run = sub.add_parser("run")
    run.add_argument("--config", required=True)

    verify = sub.add_parser("verify")
    verify.add_argument("--run-dir", required=True)

    args = parser.parse_args()
    if args.command == "run":
        runner = ExperimentRunner(load_config(args.config))
        result = runner.run()
        print(f"Completed run {runner.run_id}. Final knowledge: {result['world']['knowledge']}")
    elif args.command == "verify":
        result = verify_run(args.run_dir)
        print(f"Verified {result['event_count']} events for run {result['run_id']}")


if __name__ == "__main__":
    main()
