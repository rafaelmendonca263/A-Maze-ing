from .parsing.config_parser import parser


def main():

    config = parser(open("config.txt", "r"))
    print(config)


if __name__ == "__main__":
    main()
