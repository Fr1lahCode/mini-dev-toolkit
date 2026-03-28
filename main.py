from core.password import generate_password
from core.port_checker import check_port
from core.api_tester import test_api
from utils.i18n import I18n

def main():
    # Choose language
    lang = input("Language (en/it): ").strip().lower()
    if lang not in ["en", "it"]:
        lang = "en"

    i18n = I18n(lang)

    while True:
        print(f"\n=== {i18n.t('menu_title')} ===")
        print(f"1. {i18n.t('option_1')}")
        print(f"2. {i18n.t('option_2')}")
        print(f"3. {i18n.t('option_3')}")
        print(f"4. {i18n.t('option_4')}")

        choice = input(f"{i18n.t('choice')}: ")

        if choice == "1":
            length = int(input(f"{i18n.t('password_length')}: "))
            password = generate_password(length)
            print(f"{i18n.t('password_result')}: {password}")

        elif choice == "2":
            host = input(f"{i18n.t('host')}: ")
            port = int(input(f"{i18n.t('port')}: "))

            if check_port(host, port):
                print(i18n.t("port_open"))
            else:
                print(i18n.t("port_closed"))

        elif choice == "3":
            url = input(f"{i18n.t('api_url')}: ")

            try:
                status, text = test_api(url)
                print(f"{i18n.t('status')}: {status}")
                print(f"{i18n.t('response')}:\n{text}")
            except Exception as e:
                print(f"{i18n.t('error')}: {e}")

        elif choice == "4":
            break

        else:
            print(i18n.t("invalid"))

if __name__ == "__main__":
    main()