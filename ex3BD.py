# Eliyahu Aviya 208586339
# Esther Benzaquen 207956673

import sqlite3
import textwrap

import pandas as pd


def q1():
    return """
    SELECT *
    FROM Country
	ORDER BY SurfaceArea DESC
	LIMIT 1 OFFSET 4;
    """
def q2():
    return """
    SELECT Name, LifeExpectancy,
    CASE 
        WHEN LifeExpectancy > 75 THEN 'HIGH'
        WHEN LifeExpectancy > 50 THEN 'MED'
        ELSE 'LOW'
        END AS 'HIGH MED LOW'
    FROM Country;
    """
def q3():
    return """
    SELECT DISTINCT
        CL1.CountryCode AS CountryCode1,
        CL2.CountryCode AS CountryCode2
    FROM CountryLanguage AS CL1
    JOIN
        CountryLanguage AS CL2
        ON CL1.Language = CL2.Language
        AND CL1.CountryCode < CL2.CountryCode;
    """
def q4():
    return """
    SELECT SUBSTR(Name, 1, 1) AS StartingLetter,
    COUNT(*) AS NumOfCities
    FROM City
    GROUP BY StartingLetter
    ORDER BY StartingLetter;
    """
def q5():
    return """
    SELECT T1.Name
    FROM Country AS T1
    JOIN
        (
            SELECT CountryCode
            FROM CountryLanguage
            GROUP BY CountryCode
            HAVING
                COUNT(DISTINCT SUBSTR(Language, 1, 1)) = 1
                AND COUNT(Language) > 1
        ) AS T2
        ON T1.Code = T2.CountryCode;
    """
def q6():
    return """
    WITH RankedLanguages AS (
    SELECT CountryCode, Language, Percentage,
        ROW_NUMBER() OVER(PARTITION BY CountryCode ORDER BY Percentage DESC) as rn
        FROM CountryLanguage
    )
    SELECT T1.Name, RL.Language
    FROM Country AS T1
    JOIN
        RankedLanguages AS RL
        ON T1.Code = RL.CountryCode
    WHERE RL.rn = 1;
    """
def q7():
    return """
    SELECT T1.Name AS CountryName, T2.Language
    FROM Country AS T1
    JOIN
        CountryLanguage AS T2
        ON T1.Code = T2.CountryCode
    WHERE T2.IsOfficial = '1'
    ORDER BY T1.Name;
    """
def q8():
    return """
    SELECT Language
    FROM CountryLanguage
    GROUP BY Language
    HAVING COUNT(CountryCode) >= 3;
    """
def q9():
    return """
    SELECT Language
    FROM CountryLanguage
    GROUP BY Language
    HAVING COUNT(CountryCode) = 2;
    """
def q10():
    return """
    SELECT T1.Name
    FROM Country AS T1
    JOIN
        CountryLanguage AS T2
        ON T1.Code = T2.CountryCode
    GROUP BY T1.Name
    HAVING COUNT(T2.Language) > 3;
    """
def q11():
    return """
    SELECT COUNT(*) AS NumCountries
    FROM
    (
        SELECT CountryCode
        FROM CountryLanguage
        GROUP BY CountryCode
        HAVING COUNT(Language) > 3
    );
    """
def q12():
    return """
    SELECT COUNT(CountryCode) AS NumCountries
    FROM
    (
        SELECT CountryCode
        FROM CountryLanguage
        WHERE IsOfficial = '1'
        GROUP BY CountryCode
        HAVING COUNT(Language) = 1
    );
    """
def q13():
    return """
    SELECT COUNT(CountryCode) AS NumCountries
    FROM
    (
        SELECT CountryCode
        FROM CountryLanguage
        GROUP BY CountryCode
        HAVING
            COUNT(Language) = SUM(CASE WHEN IsOfficial = 'T' THEN 1 ELSE 0 END)
    );
    """
def q14():
    return """
    SELECT T1.Name
    FROM Country AS T1
    JOIN
        CountryLanguage AS T2
        ON T1.Code = T2.CountryCode
    WHERE T2.Language = 'Hebrew';
    """
def q15():
    return """
    SELECT T1.Name
    FROM Country AS T1
    JOIN
        CountryLanguage AS CL_Arabic
        ON T1.Code = CL_Arabic.CountryCode
        AND CL_Arabic.Language = 'Arabic'
    JOIN
        CountryLanguage AS CL_English
        ON T1.Code = CL_English.CountryCode
        AND CL_English.Language = 'English'
    GROUP BY T1.Name;
    """
def q16():
    return """
    SELECT DISTINCT T1.Name
    FROM Country AS T1
    JOIN
        CountryLanguage AS T2
        ON T1.Code = T2.CountryCode
    WHERE T2.Language IN ('Arabic', 'English');
    """
def q17():
    return """
    SELECT T1.Name
    FROM Country AS T1
    JOIN
        CountryLanguage AS T2
        ON T1.Code = T2.CountryCode
    GROUP BY T1.Name
    HAVING
        COUNT(T2.Language) = 2
        AND SUM(CASE WHEN T2.Language IN ('Arabic', 'English') THEN 1 ELSE 0 END) = 2;
    """
def q18():
    return """
    SELECT T1.Name
    FROM Country AS T1
    JOIN
        CountryLanguage AS T2
        ON T1.Code = T2.CountryCode
    WHERE
        T2.Language IN ('Arabic', 'English')
    GROUP BY T1.Name
    HAVING
        COUNT(DISTINCT T2.Language) = 1;
    """
def q19():
    return """
    SELECT T1.Name
    FROM Country AS T1
    JOIN
        CountryLanguage AS T2
        ON T1.Code = T2.CountryCode
    WHERE T2.Language = 'Arabic'
    EXCEPT
    SELECT T1.Name
    FROM Country AS T1
    JOIN
        CountryLanguage AS T2
        ON T1.Code = T2.CountryCode
    WHERE T2.Language = 'English';
    """
def q20():
    return """
    SELECT Name
    FROM Country
    WHERE
    Code NOT IN (
        SELECT CountryCode
        FROM CountryLanguage
        WHERE Language = 'English'
    );
    """
def q21():
    return """
    SELECT
        T1.Name,
        COUNT(T2.Language) AS NumLanguages
    FROM Country AS T1
    JOIN
        CountryLanguage AS T2
        ON T1.Code = T2.CountryCode
    GROUP BY T1.Name
    ORDER BY NumLanguages DESC
    LIMIT 3;
    """
def q22():
    return """
    SELECT
        T1.Name,
        T1.Continent,
        T1.SurfaceArea,
        (T1.SurfaceArea * 100.0) / T2.TotalContinentArea AS AreaPercentage
    FROM Country AS T1
    JOIN
    (
        SELECT
            Continent,
            SUM(SurfaceArea) AS TotalContinentArea
        FROM Country
        GROUP BY Continent
    ) AS T2
    ON T1.Continent = T2.Continent;
    """
def q23():
    return """
    SELECT AVG(NumLanguages) AS AverageLanguagesPerCountry
    FROM
    (
        SELECT
            CountryCode,
            COUNT(Language) AS NumLanguages
        FROM CountryLanguage
        GROUP BY CountryCode
    );
    """
def q24():
    return """
    SELECT
        (SELECT COUNT(*) FROM Country WHERE IndepYear > 1970) AS CountriesAfter1970,
        (SELECT AVG(LifeExpectancy) FROM Country WHERE Continent = 'Asia') AS AvgLifeExpectancyAsia,
        (SELECT MAX(Population) - MIN(Population) FROM Country WHERE Continent = 'Africa') AS PopDifferenceAfrica;
    """
def q25():
    return """
    SELECT
        T1.Name AS CityName,
        T2.Name AS CountryName,
    (
        SELECT GROUP_CONCAT(Language, ', ')
        FROM CountryLanguage AS T3
        WHERE T3.CountryCode = T2.Code
    ) AS AllLanguages
    FROM City AS T1
    JOIN
        Country AS T2
        ON T1.CountryCode = T2.Code
    WHERE T1.Population > 1000000;
    """
def q26():
    return """
    SELECT
        CL1.CountryCode AS CountryCode1,
        CL2.CountryCode AS CountryCode2
    FROM CountryLanguage AS CL1
    JOIN
        CountryLanguage AS CL2
        ON CL1.Language = CL2.Language
        AND CL1.CountryCode < CL2.CountryCode
    GROUP BY
        CL1.CountryCode,
        CL2.CountryCode
    HAVING COUNT(CL1.Language) >= 2;
    """
def q27():
    return """
    SELECT Name,
        GNP AS GNP_orig, 
        3 AS v,          
        GNP * 3 AS GNP_new
    FROM Country
    UNION ALL
    SELECT Name,
        GNP AS GNP_orig, 
        11 AS v,
        GNP * 11 AS GNP_new
    FROM Country
    UNION ALL
    SELECT Name,
        GNP AS GNP_orig,  
        20 AS v,
        GNP * 20 AS GNP_new
    FROM Country
    ORDER BY Name, v;
    """
def q28():
    return """
    SELECT CountryCode, Language, Percentage,
    SUM(Percentage) OVER (
        PARTITION BY CountryCode
        ORDER BY Percentage
        ROWS UNBOUNDED PRECEDING
    ) AS percent_agg_sum
    FROM CountryLanguage
    ORDER BY CountryCode, Percentage;
    """
def q29():
    return """
    WITH RankedLanguages AS (
    SELECT CountryCode, Language, Percentage,
        ROW_NUMBER() OVER(PARTITION BY CountryCode ORDER BY Percentage DESC) as rn
    FROM CountryLanguage
    )
    SELECT
        RL.CountryCode,
        RL.Language,
        RL.Percentage
    FROM RankedLanguages AS RL
    WHERE RL.rn = 1;
    """
def q30():
    return """
    SELECT T1.Name, MAX(T2.Value) AS MaxGNP
    FROM Country AS T1
    JOIN
    (
        SELECT Code, GNP AS Value FROM Country
        UNION ALL
        SELECT Code, GNPOld AS Value FROM Country
    ) AS T2
    ON T1.Code = T2.Code
    WHERE T2.Value IS NOT NULL
    GROUP BY T1.Name;
    """
def q31():
    return """
    SELECT T1.Continent, MIN(T2.MaxGNP) AS MinOfMaxGNP
    FROM Country AS T1
    JOIN
    (
        SELECT Code, MAX(Value) AS MaxGNP
        FROM
            (
                SELECT Code, GNP AS Value FROM Country WHERE GNP IS NOT NULL
                UNION ALL
                SELECT Code, GNPOld AS Value FROM Country WHERE GNPOld IS NOT NULL
            )
        GROUP BY Code
    ) AS T2
    ON T1.Code = T2.Code
    GROUP BY T1.Continent;
    """

def main():
    con = sqlite3.connect(r"World.db3")
    output_file = "query_results.txt"

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("Eliyahu Aviya 208586339\nEsther Benzaquen 207956673 \n")

        for i in range(1, 25):
            func_name = f"q{i}"
            if func_name in globals():
                query = globals()[func_name]()
                #textwrap.dedent(query)

                print("=" * 45)
                print(f"Question: {i}")
                print("The query:\n", query)

                f.write("=" * 45 + "\n")
                f.write(f"Question: {i}\n")
                f.write("The query:\n" + query + "\n")

                df = pd.read_sql_query(query, con)
                total_rows = df.shape[0]

                print("\nNum of rows:", total_rows)
                f.write(f"\nNum of rows: {total_rows}\n")

                print("\nThe results:")
                f.write("\nThe results:\n")

                if total_rows <= 10:
                    display_df = df
                else:
                    first5 = df.head(5)
                    last5 = df.tail(5)
                    display_df = pd.concat([first5, last5], ignore_index=True)

                print(display_df)
                f.write(display_df.to_string(index=False))
                f.write("\n\n")

    con.close()


if __name__ == "__main__":
    main()
