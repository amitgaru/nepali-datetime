import nepali_datetime


class TestStrftime:

    def test_strftime_date(self):
        dt = nepali_datetime.date(2077, 6, 4)
        assert dt.strftime("%m/%d/%Y") == "06/04/2077"
        assert dt.strftime("%A of %B %d %y") == "Sunday of Aswin 04 77"
        assert dt.strftime("%a %b") == "Sun Asw"

        dt = nepali_datetime.date(2077, 2, 32)
        assert dt.strftime("%d-%m-%Y") == "32-02-2077"

    def test_twelve_hour_clock_at_midnight_and_noon(self):
        for hour, period in [(0, "AM"), (12, "PM")]:
            dt = nepali_datetime.datetime(2077, 6, 4, hour, 30)
            assert dt.strftime("%I:%M %p") == "12:30 " + period
            assert dt.strftime("%i") == "१२"
            fmt = "%Y-%m-%d %I:%M %p"
            assert nepali_datetime.datetime.strptime(dt.strftime(fmt), fmt) == dt

    def test_strftime_datetime(self):
        dt = nepali_datetime.datetime(2052, 10, 29, 15, 22, 50, 2222)
        assert dt.strftime("%m/%d/%Y %I:%M:%S.%f %p %a %A %U") == "10/29/2052 03:22:50.002222 PM Mon Monday 44"


class TestStrptime:

    def test_strptime_date(self):
        assert nepali_datetime.datetime.strptime("2011-10-11", "%Y-%m-%d").date() == nepali_datetime.date(2011, 10, 11)
        assert nepali_datetime.datetime.strptime("2077-02-32", "%Y-%m-%d").date() == nepali_datetime.date(2077, 2, 32)

    def test_strptime_datetime(self):
        assert nepali_datetime.datetime.strptime("Asar 23 2025 10:00:00",
                                                 "%B %d %Y %H:%M:%S") == nepali_datetime.datetime(2025, 3, 23, 10, 0, 0)

    def test_strptime_year_special_case(self):
        assert nepali_datetime.datetime.strptime("89", "%y") == nepali_datetime.datetime(2089, 1, 1)
        assert nepali_datetime.datetime.strptime("90", "%y") == nepali_datetime.datetime(1990, 1, 1)
        assert nepali_datetime.datetime.strptime("00", "%y") == nepali_datetime.datetime(2000, 1, 1)
