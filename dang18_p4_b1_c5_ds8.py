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


def bt_dang18_p4_b1_c5_ds8(self):
    # Dạng 18: Phân tích dữ liệu tiêu dùng năng lượng sạch và môi trường
    lisdang = ['1', '2', '3', '4']
    dang = random.choice(lisdang)

    if dang == '1':
        unit = random.choice(['$\\text{kWp}$', '$\\text{kWh}$/tháng'])
        place = random.choice(['một xã', 'một phường', 'một thị trấn'])
        noidungcauhoi = ('''Một dự án năng lượng xanh muốn khảo sát tại %s về ba thông tin:\\\\
(1) \\textit{Số hộ gia đình đã lắp đặt điện mặt trời áp mái} (lấy số liệu từ báo cáo tổng hợp của Điện lực huyện).\\\\
(2) \\textit{Công suất hệ thống điện mặt trời (đơn vị: %s)} của các hộ đang sử dụng.\\\\
(3) \\textit{Mức độ hài lòng về hiệu quả tiết kiệm điện (Rất hài lòng, Hài lòng, Bình thường, Không hài lòng)} của các hộ đó.\\\\
a) Xác định phương pháp thu thập dữ liệu phù hợp cho từng nội dung $(1)$, $(2)$, $(3)$.\\\\
b) Phân loại dữ liệu của cả ba đại lượng được nêu trong dự án.''' % (place, unit))

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Xác định phương pháp thu thập dữ liệu:\\\\
- Nội dung $(1)$ lấy số liệu từ báo cáo thống kê có sẵn của Điện lực huyện nên sử dụng \\textbf{phương pháp thu thập dữ liệu gián tiếp}.\\\\
- Nội dung $(2)$ và $(3)$ cần khảo sát thực tế tại các hộ gia đình đang sử dụng hệ thống điện mặt trời nên sử dụng \\textbf{phương pháp thu thập dữ liệu trực tiếp} (thông qua phỏng vấn, lập bảng hỏi hoặc quan sát thông số kĩ thuật trên thiết bị).
\\item Phân loại dữ liệu của cả ba đại lượng:\\\\
- \\textit{Số hộ gia đình đã lắp đặt điện mặt trời}: thu được từ phép đếm nên là \\textbf{số liệu rời rạc}.\\\\
- \\textit{Công suất hệ thống điện mặt trời (%s)}: thu được từ phép đo kĩ thuật, có thể nhận giá trị thực tùy ý trong một khoảng dương nên là \\textbf{số liệu liên tục}.\\\\
- \\textit{Mức độ hài lòng về hiệu quả tiết kiệm điện}: biểu thị các mức độ đánh giá có thứ bậc nên là \\textbf{dữ liệu không là số, có thể sắp thứ tự}.
\\end{enumEX}''' % (unit))

    elif dang == '2':
        so_ho = random.choice([120, 150, 180, 200])
        noidungcauhoi = ('''Ban quản lí một khu dân cư thực hiện khảo sát thói quen sử dụng điện tiết kiệm của %s hộ gia đình theo ba tiêu chí:\\\\
(1) \\textit{Lượng điện tiêu thụ trung bình hằng tháng (đơn vị: $\\text{kWh}$)} tra cứu từ hóa đơn lưu trữ của Ban quản lí.\\\\
(2) \\textit{Số thiết bị chiếu sáng dùng bóng đèn LED} hiện có trong mỗi căn hộ.\\\\
(3) \\textit{Tần suất tắt thiết bị khi không sử dụng (Luôn luôn, Thường xuyên, Thỉnh thoảng, Hiếm khi)}.\\\\
a) Xác định phương pháp thu thập dữ liệu cho từng tiêu chí $(1)$, $(2)$, $(3)$.\\\\
b) Phân loại dữ liệu thu được ở cả ba tiêu chí trên.''' % (so_ho))

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Xác định phương pháp thu thập dữ liệu:\\\\
- Tiêu chí $(1)$ tra cứu từ dữ liệu hóa đơn đã lưu trữ nên sử dụng \\textbf{phương pháp thu thập dữ liệu gián tiếp}.\\\\
- Tiêu chí $(2)$ và $(3)$ cần tiến hành kiểm đếm và hỏi trực tiếp từng hộ gia đình nên sử dụng \\textbf{phương pháp thu thập dữ liệu trực tiếp}.
\\item Phân loại dữ liệu:\\\\
- \\textit{Lượng điện tiêu thụ trung bình ($\\text{kWh}$)}: kết quả phép đo nên là \\textbf{số liệu liên tục}.\\\\
- \\textit{Số thiết bị chiếu sáng dùng bóng đèn LED}: kết quả phép đếm nên là \\textbf{số liệu rời rạc}.\\\\
- \\textit{Tần suất tắt thiết bị khi không sử dụng}: biểu thị các mức độ có thứ bậc nên là \\textbf{dữ liệu không là số, có thể sắp thứ tự}.
\\end{enumEX}''')

    elif dang == '3':
        so_tuyen = random.choice([8, 10, 12, 15])
        noidungcauhoi = ('''Một câu lạc bộ môi trường tại trường THCS tiến hành thu thập dữ liệu về chương trình phân loại rác thải trên địa bàn gồm %s tuyến phố:\\\\
(1) \\textit{Số thùng rác phân loại đã lắp đặt} trên mỗi tuyến phố (tra cứu từ hồ sơ bàn giao của Công ty Môi trường đô thị).\\\\
(2) \\textit{Khối lượng rác nhựa thu gom được trong một tuần (đơn vị: $\\text{kg}$)} do các thành viên trực tiếp cân đo.\\\\
(3) \\textit{Đánh giá ý thức phân loại rác của người dân (Tốt, Khá, Trung bình, Chưa tốt)}.\\\\
a) Xác định phương pháp thu thập dữ liệu cho từng nội dung $(1)$, $(2)$, $(3)$.\\\\
b) Hãy phân loại dữ liệu của từng nội dung trên.''' % (so_tuyen))

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Xác định phương pháp thu thập dữ liệu:\\\\
- Nội dung $(1)$ lấy từ hồ sơ bàn giao có sẵn nên dùng \\textbf{phương pháp thu thập dữ liệu gián tiếp}.\\\\
- Nội dung $(2)$ và $(3)$ do câu lạc bộ trực tiếp cân đo và quan sát, phỏng vấn nên dùng \\textbf{phương pháp thu thập dữ liệu trực tiếp}.
\\item Phân loại dữ liệu:\\\\
- \\textit{Số thùng rác phân loại đã lắp đặt}: thu được từ phép đếm nên là \\textbf{số liệu rời rạc}.\\\\
- \\textit{Khối lượng rác nhựa thu gom ($\\text{kg}$)}: thu được từ phép cân đo nên là \\textbf{số liệu liên tục}.\\\\
- \\textit{Đánh giá ý thức phân loại rác}: các mức độ có thứ tự đánh giá nên là \\textbf{dữ liệu không là số, có thể sắp thứ tự}.
\\end{enumEX}''')

    else:
        so_tram = random.choice([6, 8, 10])
        noidungcauhoi = ('''Sở Giao thông vận tải khảo sát hiệu quả sử dụng xe buýt điện tại %s trạm trung chuyển thông qua ba chỉ số:\\\\
(1) \\textit{Tổng số lượt hành khách sử dụng vé tháng} trích xuất từ báo cáo thường niên của Trung tâm Quản lí giao thông công cộng.\\\\
(2) \\textit{Thời gian chờ xe trung bình của hành khách (đơn vị: phút)} do nhân viên khảo sát bấm giờ trực tiếp tại trạm.\\\\
(3) \\textit{Tên tuyến xe buýt hành khách thường xuyên lựa chọn (Tuyến E01, E02, E03, E04)}.\\\\
a) Chỉ rõ phương pháp thu thập dữ liệu cho từng chỉ số $(1)$, $(2)$, $(3)$.\\\\
b) Phân loại dữ liệu thu được ở từng chỉ số.''' % (so_tram))

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Xác định phương pháp thu thập dữ liệu:\\\\
- Chỉ số $(1)$ trích xuất từ báo cáo thường niên có sẵn nên dùng \\textbf{phương pháp thu thập dữ liệu gián tiếp}.\\\\
- Chỉ số $(2)$ và $(3)$ thu thập qua bấm giờ và phỏng vấn trực tiếp hành khách tại trạm nên dùng \\textbf{phương pháp thu thập dữ liệu trực tiếp}.
\\item Phân loại dữ liệu:\\\\
- \\textit{Tổng số lượt hành khách sử dụng vé tháng}: thu được từ phép đếm nên là \\textbf{số liệu rời rạc}.\\\\
- \\textit{Thời gian chờ xe trung bình (phút)}: thu được từ phép đo thời gian nên là \\textbf{số liệu liên tục}.\\\\
- \\textit{Tên tuyến xe buýt}: là danh mục phân loại không sắp thứ tự nên là \\textbf{dữ liệu không là số, không thể sắp thứ tự}.
\\end{enumEX}''')

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
