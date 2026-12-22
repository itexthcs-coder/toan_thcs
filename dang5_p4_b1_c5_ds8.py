import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def bt_dang5_p4_b1_c5_ds8(self):
    # Dạng 5: Thiết kế phiếu khảo sát văn hóa đọc và đời sống học đường
    lisdang = ['1', '2', '3', '4']
    dang = random.choice(lisdang)

    if dang == '1':
        v1, v2, v3 = random.choice([(2, 4, 6), (3, 5, 7), (1, 3, 5)])
        t1, t2 = random.choice([('25,5', '40'), ('30', '45,5'), ('20,5', '35')])
        bang_phieu = (
            "\\begin{center}\n"
            "\\begin{tabular}{|c|l|l|}\n"
            "\\hline\n"
            "\\textbf{STT} & \\textbf{Nội dung khảo sát} & \\textbf{Hình thức ghi nhận} \\\\\n"
            "\\hline\n"
            "$(1)$ & Mức độ hài lòng với ánh sáng và bàn ghế & Rất hài lòng / Hài lòng / Chưa hài lòng \\\\\n"
            "\\hline\n"
            "$(2)$ & Số lượt đến thư viện trong tháng vừa qua & Ghi số lượt cụ thể (ví dụ: $0; %s; %s; \\dots$) \\\\\n"
            "\\hline\n"
            "$(3)$ & Thời gian ngồi đọc trung bình mỗi lần (phút) & Ghi số phút (ví dụ: $%s; %s; \\dots$) \\\\\n"
            "\\hline\n"
            "\\end{tabular}\n"
            "\\end{center}" % (v1, v2, t1, t2)
        )

        noidungcauhoi = ('''Thư viện nhà trường dự định cải tạo không gian đọc sách và muốn lấy ý kiến học sinh theo mẫu phiếu khảo sát sau:
%s
a) Nên sử dụng phương pháp thu thập dữ liệu nào để đạt hiệu quả cao và đảm bảo tính đại diện cho toàn trường?\\\\
b) Xác định loại dữ liệu của từng nội dung $(1)$, $(2)$, $(3)$.''' % bang_phieu)

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Thư viện nên sử dụng \\textbf{phương pháp thu thập dữ liệu trực tiếp} bằng cách phát phiếu khảo sát (hoặc gửi biểu mẫu trực tuyến) cho một mẫu học sinh được chọn ngẫu nhiên ở tất cả các lớp thuộc cả $4$ khối $6, 7, 8, 9$ (bao gồm cả những bạn thường xuyên và ít khi đến thư viện) để đảm bảo tính đại diện.
\\item Phân loại dữ liệu của từng nội dung:\\\\
- Nội dung $(1)$ (Mức độ hài lòng): là \\textbf{dữ liệu không là số, có thể sắp thứ tự} (theo mức độ hài lòng giảm dần hoặc tăng dần).\\\\
- Nội dung $(2)$ (Số lượt đến thư viện): thu được từ phép đếm nên là \\textbf{số liệu rời rạc}.\\\\
- Nội dung $(3)$ (Thời gian ngồi đọc trung bình tính theo phút): thu được từ phép đo thời gian nên là \\textbf{số liệu liên tục}.
\\end{enumEX}''')

    elif dang == '2':
        so_mon = random.choice([4, 5, 6])
        bang_phieu = (
            "\\begin{center}\n"
            "\\begin{tabular}{|c|l|l|}\n"
            "\\hline\n"
            "\\textbf{STT} & \\textbf{Nội dung khảo sát} & \\textbf{Hình thức ghi nhận} \\\\\n"
            "\\hline\n"
            "$(1)$ & Số ngày ăn bán trú tại căng-tin trong tuần & Ghi số ngày nguyên (ví dụ: $0; 3; 5$) \\\\\n"
            "\\hline\n"
            "$(2)$ & Món ăn chính yêu thích nhất (trong $%s$ món) & Ghi tên một món ăn cụ thể \\\\\n"
            "\\hline\n"
            "$(3)$ & Thời gian xếp hàng chờ nhận suất ăn (phút) & Ghi số phút (ví dụ: $3,5; 5,2; \\dots$) \\\\\n"
            "\\hline\n"
            "\\end{tabular}\n"
            "\\end{center}" % so_mon
        )

        noidungcauhoi = ('''Ban đại diện cha mẹ học sinh phối hợp với nhà trường khảo sát chất lượng phục vụ tại căng-tin theo mẫu phiếu sau:
%s
a) Nhà trường nên chọn mẫu khảo sát và phương pháp thu thập dữ liệu như thế nào để phản ánh đúng thực tế?\\\\
b) Phân loại dữ liệu thu được ở từng nội dung $(1)$, $(2)$, $(3)$.''' % bang_phieu)

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Nhà trường nên sử dụng \\textbf{phương pháp thu thập dữ liệu trực tiếp} bằng cách phát phiếu khảo sát ngẫu nhiên cho học sinh thuộc cả $4$ khối lớp $6, 7, 8, 9$ có sử dụng dịch vụ căng-tin ở nhiều khung giờ khác nhau để đảm bảo tính khách quan và đại diện.
\\item Phân loại dữ liệu của từng nội dung:\\\\
- Nội dung $(1)$ (Số ngày ăn bán trú): thu được từ phép đếm nên là \\textbf{số liệu rời rạc}.\\\\
- Nội dung $(2)$ (Món ăn chính yêu thích nhất): là tên gọi các món ăn không phân chia thứ bậc nên là \\textbf{dữ liệu không là số, không thể sắp thứ tự}.\\\\
- Nội dung $(3)$ (Thời gian xếp hàng chờ): thu được từ phép đo thời gian nên là \\textbf{số liệu liên tục}.
\\end{enumEX}''')

    elif dang == '3':
        so_nhom = random.choice([3, 4])
        bang_phieu = (
            "\\begin{center}\n"
            "\\begin{tabular}{|c|l|l|}\n"
            "\\hline\n"
            "\\textbf{STT} & \\textbf{Nội dung khảo sát} & \\textbf{Hình thức ghi nhận} \\\\\n"
            "\\hline\n"
            "$(1)$ & Cự li chạy bền đạt được trong giờ Thể dục ($\\text{m}$) & Ghi kết quả đo (ví dụ: $820,5; 950; \\dots$) \\\\\n"
            "\\hline\n"
            "$(2)$ & Đánh giá chất lượng sân tập (Tốt / Khá / Kém) & Chọn $1$ trong $%s$ mức đánh giá \\\\\n"
            "\\hline\n"
            "$(3)$ & Số buổi tập thể thao mỗi tuần ngoài giờ học & Ghi số buổi cụ thể (ví dụ: $1; 2; 4; \\dots$) \\\\\n"
            "\\hline\n"
            "\\end{tabular}\n"
            "\\end{center}" % so_nhom
        )

        noidungcauhoi = ('''Tổ Giáo dục thể chất tiến hành lấy dữ liệu phục vụ kế hoạch nâng cấp sân bãi và dụng cụ thể thao theo bảng dưới đây:
%s
a) Để kết quả phản ánh đúng nhu cầu của học sinh toàn trường, cần áp dụng phương pháp thu thập nào?\\\\
b) Xác định loại dữ liệu của từng nội dung $(1)$, $(2)$, $(3)$.''' % bang_phieu)

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Tổ Giáo dục thể chất nên dùng \\textbf{phương pháp thu thập dữ liệu trực tiếp} thông qua quan sát, đo đạc thực tế khi học sinh thực hành và phát phiếu hỏi ngẫu nhiên cho đại diện học sinh ở tất cả các khối lớp $6, 7, 8, 9$.
\\item Phân loại dữ liệu:\\\\
- Nội dung $(1)$ (Cự li chạy bền tính bằng mét): kết quả phép đo độ dài nên là \\textbf{số liệu liên tục}.\\\\
- Nội dung $(2)$ (Đánh giá chất lượng sân tập): các mức độ có thứ tự đánh giá nên là \\textbf{dữ liệu không là số, có thể sắp thứ tự}.\\\\
- Nội dung $(3)$ (Số buổi tập thể thao): kết quả phép đếm nên là \\textbf{số liệu rời rạc}.
\\end{enumEX}''')

    else:
        so_thiet_bi = random.choice([3, 4, 5])
        bang_phieu = (
            "\\begin{center}\n"
            "\\begin{tabular}{|c|l|l|}\n"
            "\\hline\n"
            "\\textbf{STT} & \\textbf{Nội dung khảo sát} & \\textbf{Hình thức ghi nhận} \\\\\n"
            "\\hline\n"
            "$(1)$ & Thiết bị chính dùng để tự học trực tuyến & Máy tính / Máy tính bảng / Điện thoại ($%s$ loại) \\\\\n"
            "\\hline\n"
            "$(2)$ & Thời lượng tự học trên mạng mỗi ngày (giờ) & Ghi số giờ (ví dụ: $1,5; 2,25; \\dots$) \\\\\n"
            "\\hline\n"
            "$(3)$ & Số khóa học hoặc chuyên đề đã hoàn thành & Ghi số nguyên không âm (ví dụ: $0; 2; 4$) \\\\\n"
            "\\hline\n"
            "\\end{tabular}\n"
            "\\end{center}" % so_thiet_bi
        )

        noidungcauhoi = ('''Đoàn trường thiết kế phiếu khảo sát thói quen tự học trực tuyến của học sinh với ba nội dung sau:
%s
a) Nêu phương pháp thu thập dữ liệu phù hợp và cách chọn mẫu để đảm bảo tính đại diện cho toàn trường.\\\\
b) Phân loại dữ liệu tương ứng với từng nội dung $(1)$, $(2)$, $(3)$.''' % bang_phieu)

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đoàn trường nên sử dụng \\textbf{phương pháp thu thập dữ liệu trực tiếp} (qua phiếu khảo sát giấy hoặc biểu mẫu trực tuyến), đồng thời chọn mẫu ngẫu nhiên phân tầng ở tất cả các lớp thuộc cả $4$ khối $6, 7, 8, 9$ để đảm bảo tính đại diện.
\\item Phân loại dữ liệu:\\\\
- Nội dung $(1)$ (Thiết bị chính dùng để tự học): các danh mục không sắp thứ tự nên là \\textbf{dữ liệu không là số, không thể sắp thứ tự}.\\\\
- Nội dung $(2)$ (Thời lượng tự học tính bằng giờ): thu được từ phép đo thời gian nên là \\textbf{số liệu liên tục}.\\\\
- Nội dung $(3)$ (Số khóa học đã hoàn thành): thu được từ phép đếm nên là \\textbf{số liệu rời rạc}.
\\end{enumEX}''')

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
