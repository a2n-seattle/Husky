from datetime import date, datetime
import logging
import os
import re

logger = logging.getLogger(__name__)

RECORD_PATTERN = re.compile(r"^(\d{8})_(.+)\.osc$")
DEFAULT_MAX_AGE_DAYS = 90


def _parse_record(filename):
    match = RECORD_PATTERN.match(filename)
    if match is None:
        return None, None

    try:
        record_date = datetime.strptime(match.group(1), "%Y%m%d").date()
    except ValueError:
        return None, None

    return record_date, match.group(2)


def pruneRecords(dataDir = "data", today = None, maxAgeDays = DEFAULT_MAX_AGE_DAYS):
    if today is None:
        today = date.today()

    if not os.path.isdir(dataDir):
        return []

    recordsByGroup = {}
    for filename in os.listdir(dataDir):
        path = os.path.join(dataDir, filename)
        if not os.path.isfile(path):
            continue

        recordDate, group = _parse_record(filename)
        if recordDate is None:
            continue

        recordsByGroup.setdefault(group, []).append((recordDate, filename))

    deleted = []
    for groupRecords in recordsByGroup.values():
        groupRecords.sort(key = lambda item: (item[0], item[1]))
        newestDate = groupRecords[-1][0]

        for recordDate, filename in groupRecords:
            if recordDate == newestDate:
                continue

            if (today - recordDate).days <= maxAgeDays:
                continue

            path = os.path.join(dataDir, filename)
            try:
                os.remove(path)
            except FileNotFoundError:
                continue

            deleted.append(path)
            logger.info("Pruned old record " + filename)

    return deleted
