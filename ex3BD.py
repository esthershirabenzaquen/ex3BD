# Eliyahu Aviya 208586339
# Esther Benzaquen 207956673

import sqlite3
import pandas as pd


def q1():
    return """
    SELECT *
    FROM Country
	ORDER BY SurfaceArea DESC
	LIMIT 1 OFFSET 4;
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
