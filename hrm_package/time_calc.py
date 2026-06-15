from datetime import datetime as dt


def evaluate_flex_time(
    attendance_book
):
    print(
        "\n--- ĐÁNH GIÁ VI PHẠM ---"
    )

    for employee in attendance_book:
        clock_in, clock_out = (
            employee["times"]
        )

        if clock_out is None:
            continue

        start_time = dt.strptime(
            clock_in,
            "%H:%M"
        )

        end_time = dt.strptime(
            clock_out,
            "%H:%M"
        )

        latest_allowed = dt.strptime(
            "10:00",
            "%H:%M"
        )

        if start_time > latest_allowed:
            print(
                f"{employee['id']} "
                f"- Vi phạm: Đến muộn "
                f"quá 90 phút."
            )
            continue

        working_hours = (
            end_time - start_time
        ).total_seconds() / 3600

        if working_hours < 9:
            print(
                f"{employee['id']} "
                f"- Vi phạm: Về sớm, "
                f"chưa hoàn thành đủ "
                f"9 tiếng bù giờ."
            )
        else:
            print(
                f"{employee['id']} "
                f"- Hợp lệ: Hoàn thành "
                f"ca làm việc."
            )