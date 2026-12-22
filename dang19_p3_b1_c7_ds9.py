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
from decimal import Decimal, ROUND_HALF_UP

def bt_dang19_p3_b1_c7_ds9(self):
    def fmt_vn(val):
        s = str(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        n = random.choice([20, 25, 40, 50])
        w0 = random.choice([200, 250, 500])
        ws = [w0 - 2, w0 - 1, w0, w0 + 1]

        while True:
            s1 = random.randint(2, n // 4)
            s2 = random.randint(3, n // 3)
            s3 = random.randint(n // 3, n // 2 + 4)
            s4 = n - s1 - s2 - s3

            c1 = random.randint(2, n // 4)
            c2 = random.randint(3, n // 3)
            c3 = random.randint(n // 4, n // 2)
            c4 = n - c1 - c2 - c3

            pass_s = s3 + s4
            pass_c = c3 + c4
            if s4 >= 2 and c4 >= 2 and pass_s > pass_c:
                diff = Decimal((pass_s - pass_c) * 100) / Decimal(n)
                kq_str = fmt_vn(diff.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
                if len(kq_str) <= 4:
                    break

        pct_s = fmt_vn(Decimal(pass_s * 100) / Decimal(n))
        pct_c = fmt_vn(Decimal(pass_c * 100) / Decimal(n))

        # Nội dung câu hỏi
        noidungcauhoi = ('''Kiểm tra khối lượng gói bánh (chuẩn $%s\\text{ g}$) trên hai ca sản xuất sáng và chiều, mỗi ca lấy mẫu $%s$ gói, thu được hai bảng tần số:
    \\begin{center}
    \\textbf{Ca sáng:} \\quad
    \\begin{tabular}{|c|c|c|c|c|}
    \\hline
    Khối lượng ($\\text{g}$) & $%s$ & $%s$ & $%s$ & $%s$ \\\\
    \\hline
    Tần số & $%s$ & $%s$ & $%s$ & $%s$ \\\\
    \\hline
    \\end{tabular}
    \\end{center}
    \\begin{center}
    \\textbf{Ca chiều:} \\quad
    \\begin{tabular}{|c|c|c|c|c|}
    \\hline
    Khối lượng ($\\text{g}$) & $%s$ & $%s$ & $%s$ & $%s$ \\\\
    \\hline
    Tần số & $%s$ & $%s$ & $%s$ & $%s$ \\\\
    \\hline
    \\end{tabular}
    \\end{center}
    Nếu gói bánh đạt chuẩn là gói có khối lượng từ $%s\\text{ g}$ trở lên thì tỉ lệ gói bánh đạt chuẩn của Ca sáng cao hơn Ca chiều bao nhiêu phần trăm?''' % (
            w0, n,
            ws[0], ws[1], ws[2], ws[3], s1, s2, s3, s4,
            ws[0], ws[1], ws[2], ws[3], c1, c2, c3, c4,
            w0
        ))

        # Nội dung lời giải
        loigiai = ('''- Số gói bánh đạt chuẩn (từ $%s\\text{ g}$ trở lên) ở Ca sáng là $%s + %s = %s$ (gói), chiếm tỉ lệ $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\\
    - Số gói bánh đạt chuẩn ở Ca chiều là $%s + %s = %s$ (gói), chiếm tỉ lệ $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\\
    Tỉ lệ gói bánh đạt chuẩn của Ca sáng cao hơn Ca chiều là: $%s\\%% - %s\\%% = %s\\%%$.\\\\
    Vậy kết quả là $%s$.''' % (
            w0, s3, s4, pass_s, pass_s, n, pct_s,
            c3, c4, pass_c, pass_c, n, pct_c,
            pct_s, pct_c, kq_str, kq_str
        ))

        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        # Xuất câu hỏi
        content = ('\\begin{minipage}{\\textwidth} \n' +
                   '\\begin{ex}\n' +
                   str(noidungcauhoi) + '\n' +
                   str(dapan) +
                   '\\loigiai{ \n' +
                   str(loigiai) + '}\n' +
                   '\\end{ex}\n \\end{minipage} \n\n')
        return content
