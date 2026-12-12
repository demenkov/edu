"""Список использованных источников (общий для отчёта и задания)."""

BIB = [
    "Кимбалл Р., Росс М. Инструментарий хранилища данных: полное руководство по размерному моделированию. – 3-е изд. – М.: Вильямс, 2016. – 656 с.",
    "Клеппман М. Высоконагруженные приложения. Проектирование, масштабирование, поддержка. – СПб.: Питер, 2018. – 640 с.",
    "Гарсиа-Молина Г., Ульман Дж., Уидом Дж. Системы баз данных. Полный курс. – 2-е изд. – М.: Вильямс, 2016. – 1088 с.",
    "Карпова И.П. Базы данных: курс лекций и материалы для практических занятий. – СПб.: Питер, 2021. – 240 с.",
    "Костенко И.П., Ступина М.В. Обеспечение требований ACID для высоконагруженных СУБД // Молодой исследователь Дона. – 2023. – Т. 8, № 3. – С. 35–39.",
    "ГОСТ Р ИСО/МЭК 9075-1–2011. Информационные технологии. Языки баз данных. SQL. Часть 1. Структура (SQL/Framework). – М.: Стандартинформ, 2013. – 32 с.",
    "ГОСТ Р 7.0.100–2018. Библиографическая запись. Библиографическое описание. Общие требования и правила составления. – М.: Стандартинформ, 2018. – 124 с.",
    "Doan A., Halevy A., Ives Z. Principles of Data Integration. – Waltham: Morgan Kaufmann, 2012. – 520 p.",
    "Silberschatz A., Korth H.F., Sudarshan S. Database System Concepts. – 7th ed. – New York: McGraw-Hill Education, 2020. – 1376 p.",
    "Abadi D., Boncz P., Harizopoulos S. et al. The Design and Implementation of Modern Column-Oriented Database Systems // Foundations and Trends in Databases. – 2013. – Vol. 5, No. 3. – P. 197–280. – DOI: 10.1561/1900000024.",
    "Dinesh L., Devi K.G. An efficient hybrid optimization of ETL process in data warehouse of cloud architecture // Journal of Cloud Computing. – 2024. – Vol. 13. – Art. 12. – DOI: 10.1186/s13677-023-00571-y.",
    "Melnik S., Gubarev A., Long J.J. et al. Dremel: Interactive Analysis of Web-Scale Datasets // Proc. of the VLDB Endowment. – 2010. – Vol. 3, No. 1. – P. 330–339. – DOI: 10.14778/1920841.1920886.",
    "Kukreja M. Data Engineering with Apache Spark, Delta Lake, and Lakehouse. – Birmingham: Packt Publishing, 2021. – 480 p.",
    "Eagar G. Data Engineering with AWS. – 2nd ed. – Birmingham: Packt Publishing, 2023. – 636 p.",
    "Reis J., Housley M. Fundamentals of Data Engineering. – Sebastopol: O’Reilly Media, 2022. – 447 p.",
    "Koukaras P. Data Integration and Storage Strategies in Heterogeneous Analytical Systems: Architectures, Methods, and Interoperability Challenges // Information (MDPI). – 2025. – Vol. 16, No. 11. – Art. 932. – DOI: 10.3390/info16110932.",
    "Harenslak B., de Ruiter J. Data Pipelines with Apache Airflow. – Shelter Island: Manning Publications, 2021. – 480 p.",
    "Петров А. Распределённые данные. Алгоритмы работы современных систем хранения информации. – СПб.: Питер, 2021. – 336 с.",
    "Макшанов А.В., Журавлев А.Е., Тындыкарь Л.Н. Большие данные. Big Data: учебник. – 3-е изд., стер. – СПб.: Лань, 2023. – 188 с.",
    "Melnik S., Gubarev A., Long J.J. et al. Dremel: A Decade of Interactive SQL Analysis at Web Scale // Proc. of the VLDB Endowment. – 2020. – Vol. 13, No. 12. – P. 3461–3472. – DOI: 10.14778/3415478.3415568.",
    "Armbrust M., Das T., Sun L. et al. Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores // Proc. of the VLDB Endowment. – 2020. – Vol. 13, No. 12. – P. 3411–3424. – DOI: 10.14778/3415478.3415560.",
    "Mazumdar D., Hughes J., Onofre J.B. The Data Lakehouse: Data Warehousing and More // arXiv preprint. – 2023. – arXiv:2310.08697.",
    "Henke E., Peng Y., Reinecke I. et al. An Extract-Transform-Load Process Design for the Incremental Loading of German Real-World Data Based on FHIR and OMOP CDM: Algorithm Development and Validation // JMIR Medical Informatics. – 2023. – Vol. 11. – Art. e47310. – DOI: 10.2196/47310.",
    "Raasveldt M., Mühleisen H. DuckDB: an Embeddable Analytical Database // Proc. of the 2019 International Conference on Management of Data (SIGMOD ’19). – New York: ACM, 2019. – P. 1981–1984. – DOI: 10.1145/3299869.3320212.",
    "Raasveldt M., Holanda P., Gubner T., Mühleisen H. Fair Benchmarking Considered Difficult: Common Pitfalls in Database Performance Testing // Proc. of the Workshop on Testing Database Systems (DBTest ’18). – New York: ACM, 2018. – Art. 2. – DOI: 10.1145/3209950.3209955.",
    "Google Cloud. BigQuery documentation. Multi-statement transactions [Электронный ресурс]. – URL: https://cloud.google.com/bigquery/docs/transactions (дата обращения: 12.12.2026).",
    "Google Cloud. BigQuery documentation. Transform data with data manipulation language (DML) [Электронный ресурс]. – URL: https://cloud.google.com/bigquery/docs/updating-data (дата обращения: 12.12.2026).",
]



# --- Алфавитный порядок (практика кафедры): сначала кириллица, затем латиница ---
def _key(s):
    s = s.lower().replace("ё", "е")
    return (0 if "а" <= s[0] <= "я" else 1, s)


_ORDER = sorted(range(len(BIB)), key=lambda i: _key(BIB[i]))
OLD2NEW = {old + 1: new + 1 for new, old in enumerate(_ORDER)}
BIB_SORTED = [BIB[i] for i in _ORDER]


def _compress(nums):
    nums = sorted(set(nums))
    out, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(f"{nums[i]}–{nums[j]}" if j - i >= 2 else ", ".join(map(str, nums[i:j + 1])))
        i = j + 1
    return ", ".join(out)


def remap_citations(text):
    """[20–27], [1, 11, 15] в исходной нумерации → номера по алфавиту."""
    import re

    def repl(m):
        nums = []
        for part in m.group(1).split(","):
            part = part.strip()
            if "–" in part:
                a, b = map(int, part.split("–"))
                nums += list(range(a, b + 1))
            else:
                nums.append(int(part))
        if not all(n in OLD2NEW for n in nums):
            return m.group(0)
        return "[" + _compress(OLD2NEW[n] for n in nums) + "]"

    return re.sub(r"\[(\d+(?:\s*[,–]\s*\d+)*)\]", repl, text)
