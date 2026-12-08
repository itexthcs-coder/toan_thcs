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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang1_p4_b1_c5_ds7(self):
    # Dạng 1: Phân tích tính đa chiều của dữ liệu số (Số liệu đo lường vs. Mã số toán học)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        sbd_list = sorted(random.sample(range(101, 499), 5))
        sbd_str = [f"0{x}" for x in sbd_list]
        diem_list = [random.choice([6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0, 9.5]) for _ in range(5)]
        diem_vn = [str(d).replace('.', ',') if d % 1 != 0 else str(int(d)) for d in diem_list]
        tong_diem = sum(diem_list)
        tb_val = Decimal(str(tong_diem / 5)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        tb_str = str(tb_val).replace('.', ',')
        if tb_str.endswith(',00'):
            tb_str = tb_str[:-3]
        elif tb_str.endswith('0') and ',' in tb_str:
            tb_str = tb_str[:-1]

        sbd_display = ";\\ ".join(sbd_str)
        diem_display = ";\\ ".join(diem_vn)

        noidungcauhoi = (
            '''Cho bảng ghi nhận kết quả kiểm tra của $5$ thí sinh như sau:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|c|c|c|}
\\hline
Số báo danh & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
Điểm thi & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
a) Hãy phân loại hai dãy dữ liệu: Dãy A gồm các số báo danh ($%s$) và Dãy B gồm các điểm thi ($%s$).\\\\
b) Giải thích tại sao cả hai dãy đều được biểu diễn bằng các chữ số nhưng chỉ có một dãy được phép tính giá trị trung bình cộng? Tính giá trị trung bình cộng của dãy đó.'''
            % (
                sbd_str[0], sbd_str[1], sbd_str[2], sbd_str[3], sbd_str[4],
                diem_vn[0], diem_vn[1], diem_vn[2], diem_vn[3], diem_vn[4],
                sbd_display, diem_display
            )
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Phân loại hai dãy dữ liệu:\\\\
- Dãy A gồm các số báo danh ($%s$) là \\textbf{dữ liệu không là số} (dữ liệu định tính), thuộc loại có thể sắp xếp thứ tự theo mã đánh số thí sinh nhưng không mang ý nghĩa đo lường độ lớn.\\\\
- Dãy B gồm các điểm thi ($%s$) là \\textbf{dữ liệu là số} (số liệu / dữ liệu định lượng).
\\item Giải thích và tính trung bình cộng:\\\\
- Mặc dù Dãy A được viết bằng các chữ số nhưng mỗi số báo danh chỉ đóng vai trò là mã định danh để phân biệt thí sinh này với thí sinh khác, không biểu thị số lượng hay đại lượng đo lường nên các phép toán cộng, chia trung bình không có ý nghĩa thực tế.\\\\
- Dãy B biểu thị kết quả đo lường năng lực làm bài bằng điểm số nên có thể thực hiện phép tính trung bình cộng.\\\\
- Giá trị trung bình cộng của Dãy B là: $\\dfrac{%s + %s + %s + %s + %s}{5} = %s$ (điểm).
\\end{enumEX}'''
            % (
                sbd_display, diem_display,
                diem_vn[0], diem_vn[1], diem_vn[2], diem_vn[3], diem_vn[4], tb_str
            )
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + '\n'
        '\\loigiai{\n' + str(loigiai) + '\n}\n'
        '\\end{ex}\n'
        '\\end{minipage}\n\n'
    )
    return content
