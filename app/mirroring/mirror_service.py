import shutil


def mirror_gold_to_backup():

    shutil.copy(
        "data_lake/gold/kpis.parquet",
        "backup/gold_backup.parquet"
    )

    print("Mirroring complete")