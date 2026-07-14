"""
report_generator.py

Generate PDF Report

Author: Harshad Dalvi
"""

import os
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

import config


class ReportGenerator:

    def __init__(self):

        if not os.path.exists(config.REPORT_FOLDER):
            os.makedirs(config.REPORT_FOLDER)

        self.filename = os.path.join(
            config.REPORT_FOLDER,
            "PDN_Test_Report.pdf"
        )

    ##################################################

    def generate(
        self,
        statistics,
        results
    ):

        doc = SimpleDocTemplate(self.filename)

        styles = getSampleStyleSheet()

        story = []

        ##################################################

        title = Paragraph(
            "<b>Power Distribution Network Test Report</b>",
            styles["Title"]
        )

        story.append(title)

        story.append(Spacer(1,20))

        ##################################################

        story.append(

            Paragraph(

                f"<b>Date :</b> {datetime.now()}",

                styles["Normal"]

            )

        )

        story.append(

            Paragraph(

                "<b>Input Voltage :</b> 5V",

                styles["Normal"]

            )

        )

        story.append(

            Paragraph(

                "<b>Automation :</b> Python + PyVISA + SCPI",

                styles["Normal"]

            )

        )

        story.append(Spacer(1,20))

        ##################################################

        story.append(

            Paragraph(

                "<b>Voltage Statistics</b>",

                styles["Heading2"]

            )

        )

        stats_table = [

            ["Parameter","Value"]

        ]

        for key,value in statistics.items():

            stats_table.append([key, str(round(value,4))])

        table = Table(stats_table)

        table.setStyle(

            TableStyle([

                ("BACKGROUND",(0,0),(-1,0),colors.grey),

                ("TEXTCOLOR",(0,0),(-1,0),colors.white),

                ("GRID",(0,0),(-1,-1),1,colors.black),

                ("ALIGN",(0,0),(-1,-1),"CENTER"),

                ("BOTTOMPADDING",(0,0),(-1,0),10)

            ])

        )

        story.append(table)

        story.append(Spacer(1,25))

        ##################################################

        story.append(

            Paragraph(

                "<b>Rail Test Results</b>",

                styles["Heading2"]

            )

        )

        data = [

            [

                "Rail",

                "Voltage",

                "Current",

                "Ripple",

                "Status",

                "Waveform PNG",

                "Waveform CSV"

            ]

        ]

        for row in results:

            if len(row) == 7:

                data.append(row)

            elif len(row) == 6:

                data.append(row[:3] + [row[3], row[4], row[5], ""])

            else:

                data.append(row[:4] + ["", "", ""])

        result_table = Table(data)

        result_table.setStyle(

            TableStyle([

                ("BACKGROUND",(0,0),(-1,0),colors.darkblue),

                ("TEXTCOLOR",(0,0),(-1,0),colors.white),

                ("GRID",(0,0),(-1,-1),1,colors.black),

                ("ALIGN",(0,0),(-1,-1),"CENTER")

            ])

        )

        story.append(result_table)

        story.append(Spacer(1,30))

        ##################################################

        story.append(

            Paragraph(

                "<b>Acceptance Criteria</b>",

                styles["Heading2"]

            )

        )

        story.append(

            Paragraph(

                "Voltage within ±5%",

                styles["Normal"]

            )

        )

        story.append(

            Paragraph(

                "Ripple less than 50mV",

                styles["Normal"]

            )

        )

        story.append(

            Paragraph(

                "No overshoot beyond specification",

                styles["Normal"]

            )

        )

        story.append(

            Paragraph(

                "Stable Output during Load Transient",

                styles["Normal"]

            )

        )

        story.append(Spacer(1,20))

        ##################################################

        story.append(

            Paragraph(

                "<b>Conclusion</b>",

                styles["Heading2"]

            )

        )

        story.append(

            Paragraph(

                "The PDN successfully completed automated testing. "
                "All measurements were recorded automatically. "
                "Refer to waveform images and CSV logs for detailed analysis.",

                styles["Normal"]

            )

        )

        ##################################################

        doc.build(story)

        print("PDF Report Generated")
