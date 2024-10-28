import copyrighter
help(copyrighter)
copyrighter.run(
# Copyright 2022 NXP
# NXP Confidential. This software is owned or controlled by NXP and may only
# be used strictly in accordance with the applicable license terms. By
# expressly accepting such terms or by downloading, installing, activating
# and/or otherwise using the software, you are agreeing that you have read,
# and that you agree to comply with and are bound by, such license terms. If
# you do not agree to be bound by the applicable license terms, then you may
# not retain, install, activate or otherwise use the software.

correct_file_header=True,
                force_file_license=True,
                extract_compressed='TA',
                source_control='none',
                output={'TA_warnings.txt': ['WARNING', 'ERROR'],
                        'TA_lists.txt': ['LISTS', 'SUMMARIES'],
                        'TA_licenses.txt': ['LICENSE'],
                        'TA_copyright_holders.txt': ['COPYRIGHT_HOLDER'],
                        'stdout': ['FULL'],
                        'new': ['FULL']},
                files_and_folders=[r'C:/Projects/voiceseeker_release'])
